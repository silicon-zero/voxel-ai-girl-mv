# -*- coding: utf-8 -*-
"""体素 AI 娘 MV 后期处理可复用模板脚本。

功能清单（均经过两个完整项目与 20s 动作弹性测试实测验证）：
1. detect_crop_ratio(): 自动检测上下 4% 黑边（中位数亮度 < 20 判定有黑边，返回 0.088）。
2. proportional_crop_resize(): 严格等比中心裁切并缩放到目标分辨率，杜绝只裁上下导致的竖向拉伸。
3. speed_ramp_curve(): 平滑单调递增变速曲线（蓄力 ~0.78x -> 爆发 ~1.65x -> 缓冲 ~0.72x）。
4. apply_impact_fx(): 切镜首帧动态缩放震屏与短白闪冲击特效。
5. mux_audio_ffmpeg(): 使用 FFmpeg 封装 H.264 + AAC 并精准裁切音轨（可避开平台尾水印）。

依赖：numpy、opencv-python、系统 PATH 中的 ffmpeg / ffprobe。
"""

import os
import subprocess
from typing import Iterable, Optional

import cv2
import numpy as np


def detect_crop_ratio(
    frames_sample: Iterable[np.ndarray],
    band_frac: float = 0.04,
    luma_thresh: float = 20.0,
    default_crop: float = 0.088,
) -> float:
    """自动检测视频帧上下是否存在压入的细黑边。

    Args:
        frames_sample: 抽样帧列表（BGR uint8 ndarray）。
        band_frac: 上下边缘检测带占比（默认 4%）。
        luma_thresh: 边缘平均亮度阈值，低于该值视为黑边。
        default_crop: 检出黑边时上下各自裁切的比例（默认 8.8%）。

    Returns:
        建议裁切比例（0.0 表示无黑边）。
    """
    scores = []
    for frame in frames_sample:
        h = frame.shape[0]
        band = max(4, int(h * band_frac))
        top_mean = float(np.mean(frame[:band, :, :]))
        bot_mean = float(np.mean(frame[h - band:, :, :]))
        scores.append(max(top_mean, bot_mean))
    if scores and float(np.median(scores)) < luma_thresh:
        return default_crop
    return 0.0


def proportional_crop_resize(
    frame: np.ndarray,
    target_w: int = 1280,
    target_h: int = 720,
    crop_ratio: float = 0.0,
) -> np.ndarray:
    """严格等比中心裁切并缩放到目标分辨率（杜绝人物竖向拉伸）。

    Args:
        frame: 输入图像帧（BGR）。
        target_w: 输出宽度（如横屏 1280 / 竖屏 1080）。
        target_h: 输出高度（如横屏 720 / 竖屏 1920）。
        crop_ratio: 上下各自裁切的比例（0.0 表示不裁切直接缩放）。

    Returns:
        等比裁切并缩放后的目标分辨率图像帧。
    """
    if crop_ratio > 0:
        ch, cw = frame.shape[:2]
        my = int(round(ch * crop_ratio))
        nh = max(1, ch - 2 * my)
        nw = max(1, int(round(nh * target_w / target_h)))
        if nw > cw:
            # 极端宽画幅保护：以源宽为上限反推高度
            nw = cw
            nh = max(1, int(round(nw * target_h / target_w)))
            my = max(0, (ch - nh) // 2)
        mx = max(0, (cw - nw) // 2)
        frame = frame[my:my + nh, mx:mx + nw]
    return cv2.resize(frame, (target_w, target_h), interpolation=cv2.INTER_CUBIC)


def speed_ramp_curve(
    u: np.ndarray,
    peak_pos: float = 0.46,
    peak_sigma: float = 0.19,
    boost: float = 0.96,
    base_vel: float = 0.72,
    head_bias: float = 0.06,
    steps: int = 1000,
) -> np.ndarray:
    """构造严格单调递增的平滑 Speed Ramp 时间映射曲线。

    默认曲线效果：前段蓄力微缓 (~0.78x) -> 中段爆发凌厉加速 (~1.65x) -> 尾段缓冲回弹 (~0.72x)。

    Args:
        u: 归一化输出进度数组（取值 [0, 1]）。
        peak_pos: 爆发速度峰值所在的归一化位置。
        peak_sigma: 高斯加速峰宽度（越小越凌厉）。
        boost: 爆发段附加速度增益。
        base_vel: 基础慢速下限。
        head_bias: 起始蓄力段相对于尾段的轻微偏置。
        steps: 数值积分采样点数。

    Returns:
        与 u 等长的归一化源视频进度数组（严格单调递增）。
    """
    us = np.linspace(0.0, 1.0, steps)
    vel = base_vel + head_bias * (1.0 - us) + boost * np.exp(-((us - peak_pos) / peak_sigma) ** 2)
    cdf = np.cumsum(vel)
    cdf = (cdf - cdf[0]) / (cdf[-1] - cdf[0])
    return np.interp(u, us, cdf)


def apply_impact_fx(
    frame: np.ndarray,
    local_t: float,
    shake: float = 0.0,
    flash: bool = False,
    shake_dur: float = 0.18,
    flash_dur: float = 0.06,
    zoom_amp: float = 0.09,
    flash_alpha: float = 0.65,
    rng: Optional[np.random.Generator] = None,
) -> np.ndarray:
    """在镜头切入瞬间叠加动态缩放震屏与短白闪冲击。

    Args:
        frame: 输入图像帧（BGR）。
        local_t: 当前帧距离本镜起始的秒数。
        shake: 最大像素抖动幅度（0 表示关闭震屏）。
        flash: 是否启用切镜首帧短白闪。
        shake_dur: 震屏衰减时长（秒）。
        flash_dur: 白闪衰减时长（秒）。
        zoom_amp: 震屏瞬间的最大放大比例（用于遮盖位移黑边）。
        flash_alpha: 白闪初始不透明度。
        rng: 可选随机数生成器，便于复现。

    Returns:
        叠加冲击特效后的图像帧。
    """
    h, w = frame.shape[:2]
    out = frame
    if shake > 0 and local_t < shake_dur:
        if rng is None:
            rng = np.random.default_rng()
        decay = (1.0 - local_t / shake_dur) ** 2
        zoom = 1.0 + zoom_amp * decay
        dx = int(rng.uniform(-shake, shake) * decay)
        dy = int(rng.uniform(-shake, shake) * decay)
        zw, zh = int(w * zoom), int(h * zoom)
        zfr = cv2.resize(out, (zw, zh), interpolation=cv2.INTER_LINEAR)
        cx = max(0, min(zw - w, (zw - w) // 2 + dx))
        cy = max(0, min(zh - h, (zh - h) // 2 + dy))
        out = zfr[cy:cy + h, cx:cx + w].copy()

    if flash and local_t < flash_dur:
        alpha = flash_alpha * (1.0 - local_t / flash_dur)
        out = cv2.addWeighted(out, 1.0 - alpha, np.full_like(out, 255), alpha, 0)
    return out


def mux_audio_ffmpeg(
    video_noaudio: str,
    audio_path: str,
    out_path: str,
    audio_start: float = 0.0,
    duration: Optional[float] = None,
    fade_in: float = 0.0,
    fade_out: float = 0.8,
    crf: int = 17,
    preset: str = "medium",
) -> subprocess.CompletedProcess:
    """使用 FFmpeg 压制 H.264 成片并精准裁切混入音频（可避开尾水印）。

    注意：部分新版 FFmpeg 已移除 -filter_complex_script 与 -vsync，
    如后续改为复杂滤镜文件，请使用 -/filter_complex 与 -fps_mode passthrough。
    """
    if duration is None:
        # 使用 ffprobe 读取无声视频精确时长，确保音频长度对齐
        probe = subprocess.run(
            [
                "ffprobe", "-v", "error", "-show_entries", "format=duration",
                "-of", "default=noprint_wrappers=1:nokey=1", video_noaudio,
            ],
            capture_output=True, text=True, check=True,
        )
        duration = float(probe.stdout.strip())

    filters = [f"atrim={audio_start:.3f}:{audio_start + duration:.3f}", "asetpts=PTS-STARTPTS"]
    if fade_in > 0:
        filters.append(f"afade=t=in:d={fade_in:.3f}")
    if fade_out > 0 and duration > fade_out:
        filters.append(f"afade=t=out:st={duration - fade_out:.3f}:d={fade_out:.3f}")
    filter_expr = f"[1:a]{','.join(filters)}[a]"

    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    cmd = [
        "ffmpeg", "-v", "error", "-y",
        "-i", video_noaudio, "-i", audio_path,
        "-filter_complex", filter_expr,
        "-map", "0:v", "-map", "[a]",
        "-c:v", "libx264", "-crf", str(crf), "-preset", preset, "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
        out_path,
    ]
    return subprocess.run(cmd, capture_output=True, text=True)


if __name__ == "__main__":
    # 轻量自检：验证单调变速曲线、黑边检测与等比裁切尺寸
    dummy_bar = np.zeros((720, 1280, 3), dtype=np.uint8)
    dummy_bar[70:650, :, :] = 180
    ratio = detect_crop_ratio([dummy_bar])
    cropped = proportional_crop_resize(dummy_bar, 1280, 720, ratio)
    curve = speed_ramp_curve(np.linspace(0.0, 1.0, 150))
    fx = apply_impact_fx(cropped, 0.02, shake=10.0, flash=True, rng=np.random.default_rng(42))
    assert ratio > 0, "黑边检测失败"
    assert cropped.shape == (720, 1280, 3), "等比裁切输出尺寸异常"
    assert fx.shape == (720, 1280, 3), "冲击特效输出尺寸异常"
    assert np.all(np.diff(curve) >= 0), "Speed Ramp 曲线非单调递增"
    print("post_pipeline_template self-check OK:", f"ratio={ratio:.3f}", f"curve_end={curve[-1]:.3f}")
