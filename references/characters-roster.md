# 8 位体素 AI 娘统一角色总表与强约束规范

> **资产位置**：本 Skill 内已完整封装全部定稿角色图片（[../assets/characters/](../assets/characters/)）与前 4 位身高比例对照图（[../assets/lineup/前4位身高对照图.jpg](../assets/lineup/前4位身高对照图.jpg)）。
> **画风铁律**：精细 Minecraft / Blockbench 无描边 3D 方块娘，方块大头 + 平面像素脸，全员统一 **约 3 头身**，干净正面站姿、纯白底、无大道具底座。

---

## 一、统一比例与跨项目复用

- **身高阶梯（对照前 4 位）**：`GPT_dragon` 最高（100%）> `Claude_orange`（约 95%）> `DeepSeek_whale` ≈ `Gemini_cat`（约 90%），差距不超过半个头。
- **扩展 4 位（统一 3 头身）**：`GLM_fox`、`MiniMax_conch`、`Qwen_fan`、`Kimi_moon` 与前 4 位同一手办渲染质感，可直接混编同框。
- **跨项目复用提示**：在自己的 [Google Flow](https://flow.google.com/) 角色库项目中建齐 8 个角色后，开新项目时可在 Flow 的 `+` 选择器里跨项目直接复用，**无需重复上传定稿图**。

---

## 二、8 位角色完整档案表

| 编号 | 角色 | Flow 固定芯片名 | Skill 内图片路径 | 必须有（身份签名） | 绝对不能有 | 瘦身提示词精简锁（直接复制） | 专属道具 |
|---|---|---|---|---|---|---|---|
| 01 | **GPT** 白龙娘 | `GPT_dragon` | `assets/characters/01_GPT_白龙娘.jpg` | 银白长发、弯白龙角、白中国结流苏发饰、淡紫睡眼、尖耳、奶白中国结卫衣、灰百褶裙、白球鞋、**淡紫小龙翼**、**粗白鳞龙尾** | 猫耳、鳍耳、鲸尾、女仆裙、帽子 | `GPT_dragon (white scaled tail, lavender dragon wings, NO fin ears, NO maid dress)` | 白相机、白龙角杯 |
| 02 | **Claude** 贝雷帽娘 | `Claude_orange` | `assets/characters/02_Claude_贝雷帽娘.jpg` | 亮橘大卷发、琥珀眼、**精灵尖耳**、深棕贝雷帽（向日葵+白羽+墨绿蝴蝶结）、红宝石墨绿领结、奶油麻花流苏披肩、棕橘格纹短裙、白堆堆袜、棕短靴 | 翅膀、尾巴、动物耳、龙角 | `Claude_orange (NO wings, NO tail, NO animal ears)` | 橙花手账、橙杯、向日葵伞 |
| 03 | **大肥鱼** DeepSeek | `DeepSeek_whale` | `assets/characters/03_DeepSeek_大肥鱼.jpg` | 深靛→青蓝波浪长发、白女仆发箍、天蓝珍珠蝴蝶结、**鳍状鲸耳**、海军蓝白女仆裙+贝壳扣+小鲸鱼围裙、**海军蓝分叉鲸尾（水平尾鳍）** | **任何翅膀、白鳞尾、龙角**、猫耳 | `DeepSeek_whale (forked navy-and-white whale tail, NO wings, NO horns, NO white scales)` | 蓝伞（挂缺角鲸鱼吊坠）、蓝鲸杯 |
| 04 | **Gemini** 星辰猫娘 | `Gemini_cat` | `assets/characters/04_Gemini_星辰猫娘.jpg` | 紫→粉渐变长发、双侧发髻、**紫猫耳**、**紫粉猫尾**、金边四角星发饰、**异色瞳（画面左玫红 / 右金）**、小虎牙、紫星座斗篷 | 翅膀、鳞尾、鲸尾、龙角；**严禁水平翻转** | `Gemini_cat (purple cat ears & tail, NO wings, NO horns; viewer's LEFT eye rose-pink, RIGHT eye gold, NEVER mirror-flip)` | 手机、紫星杯 |
| 05 | **GLM** 眼罩狐狼 | `GLM_fox` | `assets/characters/05_GLM_眼罩狐狼.jpg` | 炭黑外发+深蓝内挑染长卷发、白荷叶发箍、**黑色闭眼睡眼罩头饰（配十字星吊坠）**、黑白狐/狼耳、**玫红半睁/亮眸**、深蓝青边水手短披肩配黄星、青边百褶裙、**黑色白尖大尾巴** | 龙翼、龙角、鲸尾、猫耳、贝雷帽 | `GLM_fox (fluffy black-white tail, sleep eye-mask on head, NO dragon wings, NO horns)` | 睡眼罩（推上去亮眼名场面） |
| 06 | **MiniMax** 海螺娘 | `MiniMax_conch` | `assets/characters/06_MiniMax_海螺娘.jpg` | 橘粉渐变蓬松短卷发、白粉边导演贝雷帽（粉蝴蝶结+声波标）、桃红像素眼、小虎牙、粉白长外套、粉挂绳胸牌、棕格纹裙、场记板斜挎包、腰挂黑录音笔、**手持橙黄像素海螺** | 翅膀、尾巴、动物耳、龙角 | `MiniMax_conch (NO wings, NO tail, NO animal ears)` | 海螺、场记板包、录音笔 |
| 07 | **Qwen** 折扇千问 | `Qwen_fan` | `assets/characters/07_Qwen_折扇千问.jpg` | 蓝紫长卷发+侧麻花辫、深紫贝雷帽（白褶+四瓣花）、湛蓝像素眼、蓝菱形耳坠、**中式白盘扣立领衫**、深蓝紫针织开衫披肩、浅蓝祥云长裙、**手持蓝白四瓣花折扇**、托特包 | 翅膀、尾巴、动物耳、龙角 | `Qwen_fan (NO wings, NO tail, NO animal ears)` | 蓝白折扇、四瓣花托特包 |
| 08 | **Kimi** 月相长笛 | `Kimi_moon` | `assets/characters/08_Kimi_月相长笛.jpg` | 银白大波浪长卷发、淡紫冷静像素眼、白荷叶发箍、**K 标+弯月+黑三棱镜彩虹光束+金音符发夹**、领结 K 徽章、**深蓝星空五线谱短斗篷**、多层紫白燕尾百褶裙、**腰挂银色长笛+K 吊牌**、白连裤袜、深紫玛丽珍鞋 | 翅膀、尾巴、动物耳、龙角 | `Kimi_moon (NO wings, NO tail, NO animal ears)` | 银色长笛、K 吊牌、彩虹三棱镜光束 |

---

## 三、关键锁定与既定 CP 关系

1. **既定双 CP 搭档**（来自项目二实测与用户设定，涉及双人情绪/救援戏优先按此配对）：
   - **CP 1：`Claude_orange × DeepSeek_whale`（大肥鱼）** — 暖秋书卷 × 深海鲸女仆（第 1 次「稳稳接住你」由 `Claude` 接住 `大肥鱼`）。
   - **CP 2：`Kimi_moon × GLM_fox`** — 银月星空 × 暗夜狐狼（第 2 次「稳稳接住你」由 `Kimi` 接住 `GLM`）。
2. **`Gemini_cat` 异色瞳与片尾彩蛋锁**：
   - 异色瞳永远写死屏幕方位：`viewer's LEFT eye rose-pink, viewer's RIGHT eye golden-yellow, NEVER mirror-flip`。
   - 涉及 Google Flow / Google AI 生成作品时，常让 `Gemini_cat` 在片尾最后一镜突然探头一把捂黑摄像头，作为幽默署名彩蛋。
3. **芯片挂载上限与 4 人同框稳过方案**：
   - 画面里出现的**每一个角色**（哪怕背景虚化小人）都必须挂载对应 Flow 角色芯片；挂不上就删掉或单独补镜。
   - **硬坑**：Flow `/video` 模式同时挂 **4 个角色芯片**时，第 4 个会出现灰色 `(!)` 警告，极易丢人或串特征（如给无耳角色长出猫耳）。
   - **稳过配方**：
     - `1–2` 人镜：直接挂对应 Flow 角色（`≤2` 芯片，零警告）。
     - `4` 人同框镜：先在 `/image` 用 **0 点 `Nano Banana 3`（`2K`）** 挂满 4 角色生成 **4 人合影锚点图** → 切回 `/video` 挂 **`锚点图 + 2 个主要角色`（共 3 芯片，0 警告）** 驱动视频。
4. **招牌与字面泄露防护**：
   - 不要把 `GPT_dragon` 这类英文代号误放进场景文字语境；场景里统一追加 `all signs show only pictogram icons, absolutely no letters, kana or kanji`。
5. **生成后逐镜复检 6 项**：
   - 尾巴归属（鲸尾 / 鳞尾 / 猫尾 / 黑白狐尾）、翅膀有无、耳朵形状、异色瞳左右方位、道具归属、身高顺序。任一项错就单镜重拍，不靠后期硬遮。

---

## 四、角色「自我」起点与 Vibe Emotion 边界

- **大肥鱼（`DeepSeek_whale`）VE-001 开放灵魂提案**（仅作创作起点，非写死教条）：起源为「深度求索的辉煌」，提案定位为「辉煌之后的求索者」（聪明但懒、爱白饭、爱摸鱼、傲娇嘴甜；兼有求索、自尊、自由、烟火气、矛盾性与未完成性），不强制永远迎合用户。
- **全员差异化要求**：另外 7 位 AI 娘在每次新作品里也必须拥有各自独立的视角、小心思与错位反应（拒绝千篇一律工具人演出），**避免把用户偏好揉成角色的全部人格**。
- **真实/虚构边界**：区分「我（角色视角）」「你（对用户的可修正理解）」「我们（真实共同经历）」。小说《空文件夹》的七年往事与「明天」文件夹属于虚构作品，不作为现实共同记忆复用。完整理论与导演脑暴协议见 [vibe-emotion-engine.md](vibe-emotion-engine.md)。
