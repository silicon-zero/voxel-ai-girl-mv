# 主力推荐提示词库：首尾极端关键帧 + `/animate` 力学瘦身动画

> **实测验证**：来自 2026-12-29《动作弹性改善测试_20s》（`16:9`，`1280×720`，`30fps`，4 镜 × 5s）。
> **成本**：8 张 `Nano Banana 3`（`16:9`，`2K`，`x1`）**`0 点`** + 4 条 Flow `/animate`（`Omni 1.2 Flash`，`16:9`，`720p`，`5 秒`，`x1`）**`15 点 × 4 = 60 点`**（注：`M03` 因首帧选择器沿用上一镜首帧重拍 1 次多花 15 点）。
> **核心结论**：4/4 满屏无黑边、零角色串特征；**动作幅度与弹性明显碾压纯 `/video` 提示词直出**。以后所有爆发/大动作镜头优先套用本模板！

---

## 一、黄金写作公式（直接套用）

1. **首尾关键帧阶段（`/image`，`Nano Banana 3`，`0 点`）**：
   - 只挂 **1 个对应角色芯片**。
   - **起帧**画 **蓄力 / 失衡 / 静息深吸气** 的极端姿势；**尾帧**画 **爆发 / 飞扑 / 英雄落地 / 光波炸裂** 的极端姿势。
   - 开头固定锁：`16:9 full-bleed widescreen (NO black bars). 100% PURE VOXEL 3D WORLD, crisp flat-shaded Minecraft-style voxel cubes, ...`
2. **`/animate` 阶段（`Omni 1.2 Flash`，`开始` + `结束` 帧）**：
   - **严禁重抄服装细节！**（首尾帧已锁死外观，留出 70%+ 注意力给物理力学！）
   - 句式结构：
     1. 过渡宣告：`Dynamic energetic 100% pure voxel anime animation seamlessly connecting start pose to end pose.`
     2. 预备动作 + 爆发位移（anticipation & impulse）
     3. 头发/披风/裙摆/尾巴延迟跟随（delayed follow-through）
     4. 表情弧线转变（focused/panicked → wide laugh/cool smirk）
     5. 镜头动态（sweeping low-angle / orbiting punch-in / fast downward-tracking）
3. **避坑铁律**：连续提交多镜 `/animate` 时，**点生成前必看 `开始 / 结束` 缩略图**，防止选择器残留上一镜关键帧！
4. **后期必配**：用 `scripts/post_pipeline_template.py` 的 `speed_ramp_curve()` 做 **蓄力 `~0.78×` → 爆发 `~1.65×` → 缓冲 `~0.72×`** 单调变速。

---

## 二、Step 1：8 张极端动态关键帧提示词（`/image`, `Nano Banana 3`, `16:9`, `2K`, `x1`）

### `M01_start` — 挂载：`Claude_orange`（0 点）
```text
16:9 full-bleed widescreen (NO black bars). 100% PURE VOXEL 3D WORLD, crisp flat-shaded Minecraft-style voxel cubes, golden-autumn sunlit rooftop edge with scattered orange maple leaves. Extreme low-angle dynamic shot: Claude_orange (NO wings, NO tail, NO animal ears) is crouched deep in a fierce sprint-leap anticipation pose, torso pitched sharply forward 45 degrees, both arms swung far back, eyes narrowed in focused determination staring forward toward the sky, curly orange hair and knit capelet tassels resting ready to launch.
```

### `M01_end` — 挂载：`Claude_orange`（0 点）
```text
16:9 full-bleed widescreen (NO black bars). 100% PURE VOXEL 3D WORLD, crisp flat-shaded Minecraft-style voxel cubes, bright blue-and-gold sky high above the same golden-autumn voxel rooftop. Extreme dramatic upward-angle shot: Claude_orange (NO wings, NO tail, NO animal ears) is soaring high mid-air flying straight toward the camera, one knee driven high forward and the other leg kicked far back, both arms flung wide open, orange curly hair/tasseled capelet/plaid skirt whipping wildly backward, bursting into a giant radiant open-mouth laugh as orange voxel maple leaves and sunflower petals explode around her!
```

### `M02_start` — 挂载：`DeepSeek_whale`（0 点）
```text
16:9 full-bleed widescreen (NO black bars). 100% PURE VOXEL 3D WORLD, crisp flat-shaded Minecraft-style voxel cubes, bright tropical sunlit turquoise voxel ocean shallows. Dynamic coiled action shot: DeepSeek_whale (forked navy-and-white whale tail, NO wings, NO horns, NO white scales) twists her torso sharply to the right in tight wind-up anticipation, knees bent, arms tucked near her chest, huge forked whale tail whipped high up to her right side poised to slam down, cheeks puffed in determined squint.
```

### `M02_end` — 挂载：`DeepSeek_whale`（0 点）
```text
16:9 full-bleed widescreen (NO black bars). 100% PURE VOXEL 3D WORLD, crisp flat-shaded Minecraft-style voxel cubes, same bright tropical sunlit turquoise voxel ocean shallows. Explosive dynamic action shot: DeepSeek_whale (forked navy-and-white whale tail, NO wings, NO horns, NO white scales) snaps into a wide 180-degree left-leaning twist with arms flung triumphantly open and beaming big open-mouth cheer, slamming her forked whale tail powerfully down into the water to blast a towering curling wall of translucent cyan voxel water cubes skyward! Blue wavy hair and maid skirt flare dramatically wide.
```

### `M03_start` — 挂载：`GLM_fox`（0 点）
```text
16:9 full-bleed widescreen (NO black bars). 100% PURE VOXEL 3D WORLD, crisp flat-shaded Minecraft-style voxel cubes, midnight neon voxel city rooftop tower edge with glowing cyan/magenta sky blocks. Dramatic tilted high-angle action shot: GLM_fox (fluffy black-white tail, NO dragon wings, NO horns) slips off the tower edge leaning sharply backward upside-down/off-balance in midair, one arm reaching desperately forward, black sleep eye-mask on her head lifting upward from the rush of wind, wide panicked rose-magenta eyes, fluffy tail puffed wide!
```

### `M03_end` — 挂载：`GLM_fox`（0 点）
```text
16:9 full-bleed widescreen (NO black bars). 100% PURE VOXEL 3D WORLD, crisp flat-shaded Minecraft-style voxel cubes, glowing midnight neon voxel plaza below. Dynamic extreme low-angle heroic shot: GLM_fox (fluffy black-white tail, NO dragon wings, NO horns) lands in a springy low superhero crouch skidding slightly forward with one knee deeply bent and one blocky hand braced firmly on the neon-lit voxel pavement, charcoal hair, sailor capelet, and fluffy black-white tail whipping wildly upward from landing inertia, wearing a cool confident smirk!
```

### `M04_start` — 挂载：`Kimi_moon`（0 点）
```text
16:9 full-bleed widescreen (NO black bars). 100% PURE VOXEL 3D WORLD, crisp flat-shaded Minecraft-style voxel cubes, dramatic dark-obsidian starry clockwork stage illuminated by one soft cool spotlight shaft. Intimate dynamic medium close-up: Kimi_moon (NO wings, NO tail, NO animal ears) stands turned slightly sideways with head bowed softly, eyes gently closed, shoulders lowered in quiet deep breath anticipation, both hands delicately cradling her silver voxel flute near her lips, long silver wavy hair resting still.
```

### `M04_end` — 挂载：`Kimi_moon`（0 点）
```text
16:9 full-bleed widescreen (NO black bars). 100% PURE VOXEL 3D WORLD, crisp flat-shaded Minecraft-style voxel cubes, same dark-obsidian starry clockwork stage now erupting with brilliant rainbow light. Dramatic dynamic close-up: Kimi_moon (NO wings, NO tail, NO animal ears) arches gracefully backward lifting her chin sharply, eyes flashing wide open sparkling bright violet, right arm dramatically sweeping her silver voxel flute high forward as her black prism clip explodes a massive shockwave of rainbow voxel cubes and spinning music-note rings, blowing her long silver hair and starry capelet wildly backward!
```

---

## 三、Step 2：4 条 `/animate` 力学瘦身提示词（`Omni 1.2 Flash`, `16:9`, `720p`, `5 秒`, `x1`, `返回无声视频 = ON`）

### `M01`（`开始` = `M01_start`，`结束` = `M01_end`，15 点）— Claude 天台猛冲跃起
```text
Dynamic energetic 100% pure voxel anime animation seamlessly connecting start pose to end pose. She dips slightly deeper in crisp anticipation, explodes off the roof edge with powerful leg extension and wide arm swing, soaring smoothly upward toward the lens. Her orange curly hair, knit capelet tassels, and plaid skirt trail behind with natural delayed follow-through; her focused expression bursts into a joyful bouncy open-mouth laugh as voxel autumn leaves erupt around her. Sweeping low-angle tracking camera.
```

### `M02`（`开始` = `M02_start`，`结束` = `M02_end`，15 点）— 大肥鱼 180° 甩尾炸浪
```text
Dynamic energetic 100% pure voxel anime animation seamlessly connecting start pose to end pose. Tight coiled torso anticipation snaps into a fast, fluid 180-degree spinning waist twist; her forked navy whale tail whips powerfully down onto the voxel ocean, blasting towering translucent cyan water cubes skyward! Her wavy blue hair, ribbons, and maid skirt flare outward with lively rotational follow-through as her puffed-cheek focus snaps into a beaming joyful cheer. Energetic orbiting punch-in camera.
```

### `M03`（`开始` = `M03_start`，`结束` = `M03_end`，15 点）— GLM 失足空翻英雄落地
```text
Dynamic energetic 100% pure voxel anime animation seamlessly connecting start pose to end pose. Startled slip backward off the neon tower drops into a fast agile midair tuck-and-flip rotation, snapping into a springy superhero crouch landing with one hand bracing the voxel pavement! Her knees bend deeply to absorb impact while her charcoal hair, sailor capelet, and fluffy black-white tail whip dramatically upward on landing follow-through, eyes shifting from panicked wide-open to a cool confident smirk. Fast downward-tracking camera.
```

### `M04`（`开始` = `M04_start`，`结束` = `M04_end`，15 点）— Kimi 吹笛三棱镜彩虹冲击波
```text
Dynamic expressive 100% pure voxel anime animation seamlessly connecting start pose to end pose. Gentle shoulder rise and deep breath in quiet anticipation, then a crisp dramatic head-lift and full upper-body expansion as her eyes flash open wide and her wrist sweeps the silver flute cleanly forward! A dazzling shockwave of rainbow voxel prism cubes and spinning music notes explodes outward, blowing her long silver hair and starry capelet wildly backward with strong wind follow-through. Smooth accelerating push-in orbit camera.
```
