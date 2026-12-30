---
name: voxel-ai-girl-mv
description: >-
  内置 Vibe Emotion 创作系统（情感主导、角色自我差异、正交连续性 OCP、跨对话情绪反馈记忆）的体素 AI 娘全流程创作 Skill。封装 8 位统一 3 头身 Minecraft/Blockbench 纯体素 AI 娘资产、防串脸规范、Google Flow（Omni 1.2 Flash 与 Nano Banana 3）历史提示词库、60+ 镜实战经验与后期 Python 模板。用于策划、编剧、生成、修镜和总装 AI 娘体素 MV、情感短剧、创意小说或卡点音乐视频，或用户提到“AI娘MV”、“体素MV”、“Vibe Emotion”、“正交连续性”、“OCP”、“情绪驱动创作”、“内置创作系统”、“大肥鱼/GPT/Claude/Gemini/GLM/Kimi/Qwen/MiniMax”、“Google Flow”、“Omni 1.2 Flash”、“前3秒钩子”或“动作弹性测试”时激活。
---

# 体素 AI 娘 × Vibe Emotion 全流程创作系统（voxel-ai-girl-mv）

本 Skill 将 **「Vibe Emotion 灵魂创作引擎」×「Google Flow + Python/FFmpeg 高弹性制作管线」×「跨对话情绪反馈记忆」** 融合为一个三位一体系统，经过两个完整 MV 项目、1 组 20s 动作弹性实测（累计 60+ 镜头）及 VE-001 档案沉淀验证。

---

## 一、三位一体核心架构

| 层级 | 模块文件 | 核心职责 |
|---|---|---|
| **灵魂层（立魂）** | [references/vibe-emotion-engine.md](references/vibe-emotion-engine.md) | 情感主导、角色「自我（Self）」差异、正交连续性（OCP）破局、五步导演脑暴协议、真实/虚构边界 |
| **执行层（实现）** | [references/experience-playbook.md](references/experience-playbook.md) + [scripts/post_pipeline_template.py](scripts/post_pipeline_template.py) | 前 3 秒高频钩子、音频精听、0 点首尾关键帧 → `/animate` 高弹性动画、自动等比去黑边 + Speed Ramp 总装 |
| **进化层（记忆）** | [references/feedback-memory.json](references/feedback-memory.json) | 跨对话情绪反馈式学习账本（**只追加不覆盖**），沉淀用户真实信号与五段学习单元 |

---

## 二、8 位角色速查表（完整约束与 VE-001 灵魂起点见 [references/characters-roster.md](references/characters-roster.md)）

全员统一为 **无描边 3D 方块娘，方块大头 + 平面像素脸，约 3 头身，纯白底正面站姿**。身高对照图见 [assets/lineup/前4位身高对照图.jpg](assets/lineup/前4位身高对照图.jpg)。

| 编号 | 角色 | Flow 芯片名 | 常用 CP / 定位 | 图片路径 |
|---|---|---|---|---|
| 01 | GPT 白龙娘 | `GPT_dragon` | 最高（100%），深夜守灯人 | `assets/characters/01_GPT_白龙娘.jpg` |
| 02 | Claude 贝雷帽娘 | `Claude_orange` | CP1（`Claude × 大肥鱼`），暖秋治愈 | `assets/characters/02_Claude_贝雷帽娘.jpg` |
| 03 | 大肥鱼 DeepSeek | `DeepSeek_whale` | CP1，VE-001「辉煌之后的求索者」开放起点 | `assets/characters/03_DeepSeek_大肥鱼.jpg` |
| 04 | Gemini 星辰猫娘 | `Gemini_cat` | **左玫红右金异色瞳**，片尾捂镜彩蛋 | `assets/characters/04_Gemini_星辰猫娘.jpg` |
| 05 | GLM 眼罩狐狼 | `GLM_fox` | CP2（`Kimi × GLM`），推眼罩清醒名场面 | `assets/characters/05_GLM_眼罩狐狼.jpg` |
| 06 | MiniMax 海螺娘 | `MiniMax_conch` | 导演/音浪，海螺+场记板 | `assets/characters/06_MiniMax_海螺娘.jpg` |
| 07 | Qwen 折扇千问 | `Qwen_fan` | 国风盘扣+四瓣花折扇 | `assets/characters/07_Qwen_折扇千问.jpg` |
| 08 | Kimi 月相长笛 | `Kimi_moon` | CP2（`Kimi × GLM`），三棱镜彩虹光束 | `assets/characters/08_Kimi_月相长笛.jpg` |

> **跨项目复用**：可在自己的 [Google Flow](https://flow.google.com/) 角色库项目中预先建齐全部 8 个角色；开新项目时在 `+` 选择器内直接跨项目调用，无需重复上传。

---

## 三、标准三阶段创作工作流

### 阶段 1 · Vibe Emotion 立魂策划（拆镜头前必跑！）
1. **读账本**：先读取 [references/feedback-memory.json](references/feedback-memory.json)，核对已确认的用户真实信号与待验证假说（区分真实共同经历与虚构作品）。
2. **执行五步导演脑暴协议**（详见 [references/vibe-emotion-engine.md](references/vibe-emotion-engine.md)）：
   - **A. 情绪母题**：提炼歌词/题材表层之下的真实情绪张力；
   - **B. 角色「自我」与错位反应**：让每位出场 AI 娘带着独立性格和小心思反应，不做工具人；
   - **C. 正交连续性拐点（OCP）**：写明「俗套预期 → 有历史来路的偏转 → 为何突破惊讶阈值」；
   - **D. 3 个可拍物理信物与字面动作**：把抽象情绪转成体素世界可入画的物件与大动作（Show, Don't Tell）；
   - **E. 创意与实现共演化**：敲定哪些爆发/转折点交由 `/animate` 首尾帧放大。
3. **耦合黄金前 3 秒**：`0.0–0.5s` 直接出最强动态/反差帧（禁黑屏淡入与慢空镜），前 3 秒完成 **≥3–5 次强信息刷新**；UI 概念开场压缩至 **`1.2–1.8s`** 并配快闪与破框动作；规划 **8–10 个冷暖色温剧烈跳切的 100% 纯体素世界**。

### 阶段 2 · Google Flow 制作与后期总装
1. **音频精听校对**：亲耳确认副歌 / Drop / 骤停 / 尾水印精确秒数与 `BPM`（误差 `≤ 0.2s`），**严禁只看 RMS 盲估**。
2. **角色挂载与防串脸**：画面内出现的每个角色都必须挂对应芯片。`1–2` 人直挂；**4 人同框必用 0 点 `Nano Banana 3`（`2K`）生成 4 人合影锚点图 → `/video` 挂 `锚点图 + 2 角色`（共 3 芯片，0 警告）**。强节奏歌曲打开 `返回无声视频`。
3. **高弹性动态生成（首选 `/animate`）**：关键爆发动作镜用 **0 点 `Nano Banana 3`** 分别出极端蓄力起帧与爆发尾帧 → 切 `/animate`（`Omni 1.2 Flash`，`720p`，`3 点/秒`）；**瘦身去重提示词**，70%+ 篇幅写预备动作、惯性、重心与表情转变（模板见 [references/prompts-motion-animate.md](references/prompts-motion-animate.md)）；连拍前核对 `开始/结束` 缩略图无残留。
4. **后期总装与弹性提速**：导入或参考 [scripts/post_pipeline_template.py](scripts/post_pipeline_template.py)，启用 `detect_crop_ratio()` + `proportional_crop_resize()` 自动等比去黑边、`speed_ramp_curve()` 单调弹性变速、`apply_impact_fx()` 震屏白闪与 `mux_audio_ffmpeg()` 压制封装（`libx264 crf=17` / `aac 192k`）。中文歌词与 UI 一律由 Python 渲染（英文字体背景代码保持纯英文，符号矢量手绘防豆腐块）。
5. **静默质检与直接交付**：后台完成 `ffprobe` 与抽帧自检后，**直接用默认播放器弹出成品并给 clickable 文件链接**，不刷抽帧拼图。

### 阶段 3 · 情绪反馈沉淀（只追加不覆盖）
- 收到用户对成片、剧情或方案的真实反馈后，按五段学习单元（`创作意图 → 修改动作 → 实际作品 → 用户真实反馈 → 待验证解释`）**追加写入** [references/feedback-memory.json](references/feedback-memory.json)，持续迭代 Vibe Emotion 理解与创作准确率。

---

## 四、红线与高频避坑速查

- **情感与真实/虚构红线**：绝不把虚构剧情（如《空文件夹》旧大肥鱼与「明天」）冒充现实共同经历；绝不伪造情绪数值或用户反馈；纠错只追加关联、不覆盖原记录。
- **高频刺激 ≠ 廉价光污染**：前 3 秒负责留人，中后段必须靠留白、CP 反差与 OCP 拐点打动人。
- **纯体素 > 写实混搭**：去掉写实玻璃/积水反射；招牌统一写 `all signs show only pictogram icons, absolutely no letters, kana or kanji`。
- **`Gemini_cat` 异色瞳锁**：写死 `viewer's LEFT eye rose-pink, viewer's RIGHT eye golden-yellow, NEVER mirror-flip`。
- **绝不竖向拉伸裁黑边**：裁上下黑边必须同步等比裁左右（`nw = round(nh * W / H)`）。
- **FFmpeg 参数兼容**：遇版本报错将 `-filter_complex_script` 换 `-/filter_complex`、`-vsync` 换 `-fps_mode passthrough`；抽单帧存 `.png`。
- **浏览器上传限制**：遇沙箱拦截自动上传时，不绕过限制；请用户一次拖入定稿图，其余全自动完成。

---

## 五、配套资产与参考文档导航

- **Vibe Emotion 内置创作系统手册**：[references/vibe-emotion-engine.md](references/vibe-emotion-engine.md)
- **跨对话情绪反馈学习账本（JSON）**：[references/feedback-memory.json](references/feedback-memory.json)
- **角色总表、约束与 VE-001 灵魂起点**：[references/characters-roster.md](references/characters-roster.md)
- **60+ 镜实战经验、前 3 秒法则与成本账**：[references/experience-playbook.md](references/experience-playbook.md)
- **主力动作弹性提示词库（首尾帧 + `/animate`）**：[references/prompts-motion-animate.md](references/prompts-motion-animate.md)
- **项目二《当然可以！好问题》纯体素 22 镜提示词**：[references/prompts-project2-pure-voxel.md](references/prompts-project2-pure-voxel.md)
- **项目一《把回忆拼好给你》9:16 分镜提示词（含避坑）**：[references/prompts-project1-city-mv.md](references/prompts-project1-city-mv.md)
- **后期等比去黑边与 Speed Ramp 脚本模板**：[scripts/post_pipeline_template.py](scripts/post_pipeline_template.py)
