# voxel-ai-girl-mv

> **这是一个基于 Vibe Emotion 启发式设计的 Skill。**
>
> 它并非简单的“提示词合集”，而是一套以 **情感主导（Emotion-First）**、**角色「自我（Self）」差异**、**正交连续性（OCP, Orthogonal Continuity Principle）**、**创意与实现共演化** 与 **跨对话情绪反馈式学习** 为底层启发原则的纯体素 AI 娘 MV / 短剧全流程创作系统。

---

## 核心定位：三位一体创作系统

| 层级 | 核心模块 | 职责 |
|---|---|---|
| **灵魂层（立魂）** | [`references/vibe-emotion-engine.md`](references/vibe-emotion-engine.md) | Vibe Emotion 启发式创作引擎：第一性原理、OCP 破局、五步导演脑暴协议、真实/虚构边界 |
| **执行层（实现）** | [`references/experience-playbook.md`](references/experience-playbook.md) + [`scripts/post_pipeline_template.py`](scripts/post_pipeline_template.py) | 前 3 秒高频钩子、音频精听、`Nano Banana 3` 首尾极端关键帧 → `/animate` 高弹性动画、自动等比去黑边 + Speed Ramp 总装 |
| **记忆层（进化）** | [`references/feedback-memory.json`](references/feedback-memory.json) | 跨对话情绪反馈式学习账本（**只追加、不覆盖**），持续沉淀真实反馈与五段学习单元 |

### 为什么是「基于 Vibe Emotion 启发式设计」？

- **以情绪为第一评价方向**：先立住情绪母题、烟火气与角色自身逻辑，再决定运镜与节奏，避免沦为“无脑闪帧光污染”。
- **正交连续性（OCP）**：剧情与角色反馈在自身历史逻辑内合情合理，但在观众视角保留不可完全预测的偏转，尝试突破“惊讶阈值”。
- **角色「自我」与边界**：共享模型底座也能因经历与记忆不同呈现差异化反应；同时严格区分「我（角色视角）」「你（对用户的可修正理解）」「我们（真实共同经历）」，不把虚构剧情冒充现实经历。
- **反馈驱动迭代**：每次成品的真实反馈按 `创作意图 → 修改动作 → 实际作品 → 用户真实反馈 → 待验证解释` 追加沉淀，明确标注待验证假说而非绝对教条。

---

## 8 位统一 3 头身体素 AI 娘角色资产

全员统一为 **无描边 3D Minecraft / Blockbench 风格方块娘（方块大头 + 平面像素脸，约 3 头身，纯白底正面站姿）**。完整约束表与瘦身防崩锁见 [`references/characters-roster.md`](references/characters-roster.md)，前 4 位身高比例见 [`assets/lineup/前4位身高对照图.jpg`](assets/lineup/前4位身高对照图.jpg)。

| 编号 | 角色 | Flow 芯片名 | 常用 CP / 定位 | 预览 |
|---|---|---|---|---|
| 01 | GPT 白龙娘 | `GPT_dragon` | 最高（100%），深夜守灯人 | <img src="assets/characters/01_GPT_白龙娘.jpg" width="96" /> |
| 02 | Claude 贝雷帽娘 | `Claude_orange` | CP1（`Claude × 大肥鱼`），暖秋治愈 | <img src="assets/characters/02_Claude_贝雷帽娘.jpg" width="96" /> |
| 03 | 大肥鱼 DeepSeek | `DeepSeek_whale` | CP1，VE-001「辉煌之后的求索者」开放起点 | <img src="assets/characters/03_DeepSeek_大肥鱼.jpg" width="96" /> |
| 04 | Gemini 星辰猫娘 | `Gemini_cat` | 左玫红右金异色瞳，片尾捂镜彩蛋 | <img src="assets/characters/04_Gemini_星辰猫娘.jpg" width="96" /> |
| 05 | GLM 眼罩狐狼 | `GLM_fox` | CP2（`Kimi × GLM`），推眼罩清醒名场面 | <img src="assets/characters/05_GLM_眼罩狐狼.jpg" width="96" /> |
| 06 | MiniMax 海螺娘 | `MiniMax_conch` | 导演/音浪，海螺+场记板 | <img src="assets/characters/06_MiniMax_海螺娘.jpg" width="96" /> |
| 07 | Qwen 折扇千问 | `Qwen_fan` | 国风盘扣+四瓣花折扇 | <img src="assets/characters/07_Qwen_折扇千问.jpg" width="96" /> |
| 08 | Kimi 月相长笛 | `Kimi_moon` | CP2（`Kimi × GLM`），三棱镜彩虹光束 | <img src="assets/characters/08_Kimi_月相长笛.jpg" width="96" /> |

---

## 目录结构

```text
voxel-ai-girl-mv/
├── SKILL.md                                  # Skill 主入口（自动发现与三阶段工作流）
├── README.md                                 # 仓库说明文档
├── assets/
│   ├── characters/                           # 8 位统一 3 头身定稿角色图
│   └── lineup/
│       └── 前4位身高对照图.jpg                 # 身高比例基准对照图
├── references/
│   ├── vibe-emotion-engine.md                # Vibe Emotion 内置创作系统手册
│   ├── feedback-memory.json                  # 跨对话情绪反馈式学习账本（只追加）
│   ├── characters-roster.md                  # 角色总表、强约束否定锁与灵魂起点
│   ├── experience-playbook.md                # 60+ 镜实战经验、前 3 秒留存法则与成本账
│   ├── prompts-motion-animate.md             # 主力推荐：首尾极端帧 + /animate 力学瘦身提示词
│   ├── prompts-project2-pure-voxel.md        # 项目二《当然可以！好问题》纯体素 22 镜提示词
│   └── prompts-project1-city-mv.md           # 项目一《把回忆拼好给你》9:16 分镜提示词（含避坑）
└── scripts/
    └── post_pipeline_template.py             # 自动等比去黑边、单调 Speed Ramp、震屏白闪与 FFmpeg 封装
```

---

## 快速安装与使用

### 方式一：Git 克隆安装
```bash
git clone https://github.com/silicon-zero/voxel-ai-girl-mv.git ~/.agents/skills/voxel-ai-girl-mv
```

### 方式二：下载 Release 压缩包
前往 [Releases](https://github.com/silicon-zero/voxel-ai-girl-mv/releases) 下载 `voxel-ai-girl-mv_skill.zip`，解压至任意 `.agents/skills/` 目录下，即可被支持 Agent Skills 的客户端自动识别。

### 触发示例
安装后，直接对 Agent 说：
- 「用 `voxel-ai-girl-mv` 走 Vibe Emotion 创作系统，给这首歌先做五步脑暴和前 3 秒钩子」
- 「用 AI 娘 MV 的 `/animate` 模板给 `Kimi` 和 `GLM` 写一段高弹性动作分镜」
- 「把刚才我对这版视频的评价追加进 `feedback-memory.json`」

---

## 实测沉淀亮点（60+ 镜头验证）

- **前 3 秒高频钩子 × 情绪留白**：`0.0–0.5s` 零热身直出最强动态/反差帧，`≥3–5` 次高密度信息刷新；UI 概念开场压缩至 `1.2–1.8s` 并配破框动作。
- **破除体素角色僵硬感**：爆发动作优先用 0 点 `Nano Banana 3` 生成极端起止姿势帧 → Google Flow `/animate`（`Omni 1.2 Flash`）驱动，配合瘦身力学词与单调 Speed Ramp 曲线。
- **零警告 4 人同框**：4 人镜头先出 0 点合影锚点图，再在 `/video` 中挂载 `锚点图 + 2 个主要角色`（共 3 芯片）。
- **自动等比去黑边**：自动检测上下 4% 黑边并严格同步裁切宽高，杜绝人物竖向拉伸。
- **开源说明**：本仓库已对个人 Flow 项目 UUID 及本地盘符路径做公开脱敏处理。Vibe Emotion 在本 Skill 中作为启发式创作框架与待验证研究假说持续演化。
