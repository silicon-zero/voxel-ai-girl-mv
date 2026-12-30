# 项目二提示词全集：《当然可以！好问题（稳稳地接住你）》100% 纯体素横屏 MV

> **规格**：Google Flow `Omni 1.2 Flash`，`16:9`，`720p`，`x1`，**`返回无声视频 = ON`**（音频纯用原曲 `25531_audio.m4a`，`90.80s`，切掉 `91.5s+` 抖音尾音）。
> **实测复盘**：
> - ✅ **最大亮点**：100% 纯体素世界（去写实反光/文字）在穿门、甩镜、滑道、烟花中稳定性极高；10 个冷暖色温剧烈跳切的大场景无字幕也很抓人；`v2_group4 → V21` 实现零警告 4/4 同框；`V22` `Gemini_cat` 异色瞳正确且成功捂黑镜头收尾。
> - ⚠️ **改进提示**：这批属于纯 `/video` 提示词且重复抄写了服装外观，角色动作略显僵硬。下次拍新片请将**核心爆发动作镜**升级为 [prompts-motion-animate.md](prompts-motion-animate.md) 的「0 点首尾关键帧 → `/animate` + 瘦身力学词」写法！
> - ⚠️ **黑边提醒**：标注 `CROP 8.8%` 的镜头在成片中自动/手动做了等比中心裁切去黑边。

---

## 一、`hook15` 高能动作三镜（早期 0–15s 样片实测，含 `P_fall` 复用进 v2）

### `P_dodge` — `4 秒` — 挂载：`GLM_fox` + `MiniMax_conch`
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge), dynamic high-energy action shot. 100% PURE VOXEL 3D WORLD, bright vibrant daylight candy colors, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO readable text, NO letters, NO kanji, NO UI). Fast exhilarating forward camera tracking straight ahead as two distinct voxel girls burst boldly forward toward camera, shattering through colorful floating glowing voxel barrier walls (cyan wall, magenta wall, yellow flower wall) that explode outward into sparkling flying voxel cubes! On the LEFT is the charcoal-black blue-streaked voxel wolf-fox girl (black sleep eye-mask on head, black-and-white fox ears, sleepy rose eyes turning determined, navy-teal sailor capelet, fluffy black tail with white tip, NO dragon wings, NO horns); on the RIGHT is the cheerful orange-to-pink short curly-haired voxel director girl (white-and-pink beret, pink bow, white-and-pink long coat, brown plaid skirt, crossbody clapperboard bag, NO wings, NO tail, NO animal ears). Fierce joyful momentum, flying pixel debris bursts, crisp sharp voxel geometry.
```

### `P_fall` — `4 秒` — 挂载：`DeepSeek_whale`（v2 复用为 `11.60–12.60s` 坠落镜）
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge), dramatic high-speed vertical plummeting action shot. 100% PURE VOXEL 3D WORLD, bright daylight sky-blue clouds and distant pastel floating voxel islands below, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO readable text, NO letters, NO UI). Dynamic top-down / tilted tracking camera plunging rapidly downward right alongside the deep indigo-blue wavy-haired voxel whale maid girl (white ruffled maid headband, sky-blue pearl bow, fin ears, navy-and-white maid dress with whale apron, forked navy-and-white whale tail, NO wings, NO horns, NO white scales). She is free-falling upside-down/backwards from high in the sky, waving her arms in startled panic, her wavy blue hair and skirt fluttering wildly upward from intense wind rush, white fluffy voxel cloud blocks streaking violently upward past the camera lens to emphasize thrilling gravity and falling speed! Crisp sharp voxel geometry throughout.
```

### `P_catch` — `4 秒` — 挂载：`GLM_fox` + `DeepSeek_whale`（早期组合）
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge), dramatic low-angle heroic impact shot. 100% PURE VOXEL 3D WORLD, sunny bright green pastel voxel meadow covered in tiny colorful voxel flowers with floating voxel clouds above, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO readable text, NO letters, NO UI). Dramatic payoff action: the charcoal-black blue-streaked voxel wolf-fox girl (black sleep eye-mask on head, black-and-white fox ears, rose eyes, navy-teal sailor capelet, fluffy black tail with white tip, NO dragon wings, NO horns) stands braced with open arms, then catches the plummeting deep indigo-blue voxel whale maid girl (white maid headband, sky-blue pearl bow, fin ears, navy-and-white maid dress, forked navy-and-white whale tail, NO wings, NO horns, NO white scales) securely right into her arms! Upon impact, GLM crouches smoothly to absorb the landing while a huge joyful circular shockwave of pink voxel flower petals, white sparkles, and golden voxel stars blasts outward across the green meadow! Then both look at each other and break into happy relieved smiles. Dynamic camera punch-in on the catch impact. Crisp sharp voxel cubes.
```

---

## 二、`v2` 双 CP 纯净版全部 22 镜 + `v2_group4` 锚点图

### 幕 1：Drop 1 + CP1（`Claude × 大肥鱼`）首次「稳稳接住你」

#### `V01_piano_run` — `4 秒` — 挂载：`Claude_orange` + `DeepSeek_whale`
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). Exhilarating low-angle fast forward tracking shot zooming down a colossal floating black-and-white voxel piano-key highway suspended in a bright sunny sky with fluffy blocky clouds! Running and hopping joyfully across the giant piano keys toward the camera are two distinct voxel girls — LEFT: orange-haired girl (wavy orange hair, brown beret with sunflower/feather/green bow, pointed elf ears, cream tasseled cable-knit capelet, plaid skirt, brown boots, holding an orange flower book, NO wings, NO tail, NO animal ears); RIGHT: deep indigo-blue wavy-haired whale maid girl (white maid headband, sky-blue pearl bow, fin ears, navy-and-white maid dress with whale apron, forked navy-and-white whale tail, NO wings, NO horns, NO white scales). Every giant piano key they step on lights up and bursts a tall glowing pillar of warm orange or sky-blue voxel light cubes!
```

#### `V02_star_train` — `4 秒` — 挂载：`Kimi_moon` + `GLM_fox`（⚠️ 需 `CROP 8.8%`）
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). High-energy sweeping whip-pan shot on a starry indigo-violet voxel railway viaduct in the night sky as a dazzling glowing golden-and-cyan voxel star-train rushes past behind them! Standing along the bridge railing: LEFT is the silver-white wavy-haired musician girl (white ruffled headband, navy K bow with crescent moon and black prism casting a crisp rainbow voxel light curtain across the sky, starry navy capelet, playing a silver voxel flute, NO wings, NO tail, NO animal ears); RIGHT is the charcoal-black blue-streaked wolf-fox girl (black sleep eye-mask on head, black-and-white fox ears, sleepy rose eyes, navy-teal sailor capelet, fluffy black tail with white tip, NO dragon wings, NO horns) turning sharply with a cool confident smile and waving toward the camera.
```

#### `V03_gates_cp1` — `4 秒` — 挂载：`Claude_orange` + `DeepSeek_whale`
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). Thrilling high-speed forward FPV camera rush bursting boldly straight ahead through two consecutive towering glowing voxel portal walls! First they shatter through a warm golden-autumn sunflower-and-book-page voxel gate bursting orange-gold leaf cubes; next they smash straight through a sparkling translucent cyan-blue ocean-wave voxel gate bursting aqua water cubes! LEFT: orange-haired girl (brown beret with sunflower, pointed elf ears, cream knit capelet, plaid skirt, NO wings, NO tail, NO animal ears); RIGHT: deep indigo-blue whale maid girl (white maid headband, blue pearl bow, fin ears, navy-white maid dress, forked navy whale tail, NO wings, NO horns, NO white scales). Fierce joyful momentum, crisp flying voxel debris!
```

#### `V04_gates_cp2` — `4 秒` — 挂载：`Kimi_moon` + `GLM_fox`
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). Thrilling high-speed forward FPV camera rush bursting boldly straight ahead through two consecutive towering glowing voxel portal walls in a vibrant twilight sky! First they smash straight through a sleek charcoal-black starry neon-teal voxel gate bursting glowing cyan stars; next they smash through a luminous silver-purple crescent-moon music-note voxel gate bursting rainbow note cubes! LEFT: silver-white wavy-haired musician girl (white headband, navy K bow with moon & prism, starry capelet, silver flute, NO wings, NO tail, NO animal ears); RIGHT: charcoal-black blue-streaked wolf-fox girl (black sleep eye-mask on head, fox ears, rose eyes, navy-teal capelet, black-and-white fluffy tail, NO dragon wings, NO horns). Crisp flying voxel debris!
```

#### `V05_claude_catch_ds` — `4 秒` — 挂载：`Claude_orange` + `DeepSeek_whale`
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). Heartwarming heroic low-angle impact shot in a vibrant golden-autumn voxel meadow filled with tiny sunflowers and orange maple leaves! The orange-haired girl (brown beret with sunflower, pointed elf ears, cream tasseled cable-knit capelet, plaid skirt, brown boots, NO wings, NO tail, NO animal ears) slides forward with open arms and cleanly catches the plummeting deep indigo-blue whale maid girl (white maid headband, sky-blue pearl bow, fin ears, navy-white maid dress with whale apron, forked navy-white whale tail, NO wings, NO horns, NO white scales) securely in a sturdy princess-carry hug — NO overlapping body clipping! Upon landing catch, a massive joyful circular shockwave of golden voxel sunflower petals and bright orange voxel maple leaves erupts outward! Both look into each other's eyes and burst into radiant happy smiles.
```

---

### 幕 2：主歌 A · 冷蓝雨夜到暖秋治愈

#### `V06_rain_busstop` — `4 秒` — 挂载：`DeepSeek_whale`
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). Quiet poignant blue-hour midnight shot at a lonely minimalist voxel bus shelter with cool falling square cyan raindrop cubes and glowing pale-blue streetlamp blocks. Sitting alone hugging her knees on the wooden voxel bench with bowed head and drooping forked navy-and-white whale tail is the deep indigo-blue wavy-haired whale maid girl (white maid headband, sky-blue pearl bow, fin ears, navy-white maid dress with whale apron, NO wings, NO horns, NO white scales). Gentle subtle rain motion, slow quiet camera push-in.
```

#### `V07_claude_umbrella_clear` — `4 秒` — 挂载：`Claude_orange` + `DeepSeek_whale`（⚠️ 需 `CROP 8.8%`）
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). Magical comforting color-shift shot at the rainy voxel bus shelter: on the right, the deep indigo-blue whale maid girl (white maid headband, blue bow, fin ears, navy-white maid dress, forked whale tail, NO wings, NO horns) sits beneath a small wobbling dark-grey voxel storm cloud above her head; from the left, the orange-haired girl (brown beret with sunflower, pointed elf ears, cream knit capelet, plaid skirt, NO wings, NO tail, NO animal ears) steps in holding a bright warm orange sunflower-shaped voxel umbrella overhead and waves her free hand gracefully, shattering the dark-grey storm cloud into shimmering warm golden pixel stardust! As the dust expands, the cold blue rain transforms instantly into warm sunlit golden-autumn glow. Both smile warmly at each other.
```

#### `V08_claude_understand` — `4 秒` — 挂载：`Claude_orange`
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). Dramatic reverse-explosion epiphany shot inside a floating golden-autumn voxel library courtyard with maple trees: dozens of scattered pale-blue memory book-page voxel blocks fly backward and gather rapidly in midair around the orange-haired girl (wavy orange hair, brown beret with sunflower/feather/green bow, pointed elf ears, cream tasseled cable-knit capelet, plaid skirt, brown boots, NO wings, NO tail, NO animal ears). The glowing pages lock into a radiant spinning golden sunflower voxel halo behind her as the camera smoothly pushes in; she looks straight into the lens with deep gentle understanding and a warm reassuring smile and nod.
```

#### `V09_cp1_trust` — `4 秒` — 挂载：`Claude_orange` + `DeepSeek_whale`（⚠️ 需 `CROP 8.8%`）
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). Tender close-medium shot in a sunlit warm-autumn voxel courtyard with floating golden sparkles: on the right, the deep indigo-blue wavy-haired whale maid girl (white maid headband, sky-blue pearl bow, fin ears, navy-white maid dress with whale apron, forked navy-white whale tail, NO wings, NO horns, NO white scales) shyly tilts her head smiling as she gently hands forward a glowing sky-blue voxel crystal whale-heart. On the left, the orange-haired girl (brown beret with sunflower, pointed elf ears, cream knit capelet, plaid skirt, NO wings, NO tail, NO animal ears) carefully receives it with both hands, holds it warmly close to her chest, and closes her eyes with a deeply grateful smile.
```

---

### 幕 3：Drop 2 · CP2（`Kimi × GLM`）极光狂飙与第 2 次「稳稳接住你」

#### `V10_moon_bridge` — `4 秒` — 挂载：`Kimi_moon` + `GLM_fox`
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). Epic rapid forward camera push-in along a suspended glowing ice-crystal crescent-moon voxel bridge soaring under a deep-violet starry sky streaked with luminous cyan-purple voxel aurora ribbons! Standing steadily side by side at the end of the bridge with hair and capes billowing dramatically in the night wind: LEFT is the silver-white wavy-haired musician girl (white ruffled headband, navy K bow with moon & prism, starry navy capelet, silver flute, NO wings, NO tail, NO animal ears); RIGHT is the charcoal-black blue-streaked wolf-fox girl (black sleep eye-mask on head, fox ears, sleepy rose eyes, navy-teal sailor capelet, fluffy black tail with white tip, NO dragon wings, NO horns).
```

#### `V11_cp2_neon_glide` — `5 秒` — 挂载：`Kimi_moon` + `GLM_fox`
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). Exhilarating high-speed FPV tracking shot zooming down a winding midnight-neon cyber voxel sky-rail past glowing voxel Ferris wheels and brightly lit blocky night-city towers! Surfing joyfully side by side toward camera: LEFT is the silver-white wavy-haired musician girl (white headband, navy K bow with black prism casting rainbow voxel light trails, starry capelet, NO wings, NO tail, NO animal ears) gliding on a glowing rainbow musical-staff voxel board; RIGHT is the charcoal-black blue-streaked wolf-fox girl (black sleep eye-mask on head, fox ears, navy-teal capelet, fluffy black-white tail, NO dragon wings, NO horns) carving sharply on a glowing cyan-black starlight voxel hoverboard! Bursting pastel music-note cubes and shooting-star voxels trail behind them!
```

#### `V12_glm_fall` — `4 秒` — 挂载：`GLM_fox`
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). Dramatic high-speed skydiving free-fall shot through a deep indigo starry night sky filled with glowing pastel voxel clouds far below and bright upward speed lines! Plunging backward/upside-down in midair is the charcoal-black blue-streaked wolf-fox girl (black-and-white fox ears, navy-teal sailor capelet, charcoal pleated skirt, fluffy black tail with white tip, NO dragon wings, NO horns). The black sleep eye-mask on her head lifts/flaps wildly in the fierce wind rush, her rose eyes widen in rare startled panic, her arms flail and her fluffy tail puffs as night-sky cloud cubes streak rapidly upward past the lens!
```

#### `V13_kimi_catch_glm` — `4 秒` — 挂载：`Kimi_moon` + `GLM_fox`
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). Dramatic heroic catch shot under a sparkling indigo starry sky: a dazzling rainbow voxel prism beam splits the night clouds as the silver-white wavy-haired musician girl (white ruffled headband, navy K bow with moon & prism, starry navy capelet, swallowtail skirt, NO wings, NO tail, NO animal ears) swoops in and cleanly catches the falling charcoal-black blue-streaked wolf-fox girl (black sleep eye-mask on head, fox ears, navy-teal sailor capelet, fluffy black-white tail, NO dragon wings, NO horns) securely in a sturdy princess-carry hug — NO body clipping! Landing gently on a starlit voxel floor, a radiant circular shockwave of colorful voxel music notes and glowing white pixel stars blasts outward! Kimi smiles tenderly while GLM blushes in surprised relief.
```

---

### 幕 4：主歌 B · 三大色温奇观 + 凌晨 3 点双 CP 撒糖

#### `V14_gold_scale` — `4 秒` — 挂载：`Claude_orange` + `DeepSeek_whale`（⚠️ 需 `CROP 8.8%`）
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). Dramatic warm-gold grand voxel library hall with towering sunlit bookshelves and a colossal floating golden voxel balance scale tilted heavily down on the dark-red right pan. LEFT: orange-haired girl (brown beret with sunflower, pointed elf ears, cream knit capelet, plaid skirt, NO wings, NO tail, NO animal ears) waves open a glowing golden book; RIGHT: deep indigo-blue whale maid girl (white maid headband, blue pearl bow, fin ears, navy-white maid dress, forked navy whale tail, NO wings, NO horns, NO white scales) cheerfully flicks her whale tail to tap the scale — instantly the giant golden scale snaps triumphantly level and shatters the dark-red blocks into glittering golden voxel flower petals!
```

#### `V15_clockwork_core` — `4 秒` — 挂载：`Kimi_moon`（⚠️ 需 `CROP 8.8%`）
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). High-contrast dramatic dark-obsidian-and-molten-gold chamber filled with colossal rotating black-and-gold voxel clockwork gears! Standing at center in a shaft of glowing light, the silver-white wavy-haired musician girl (white ruffled headband, navy K bow with moon & black prism, starry navy capelet, swallowtail skirt, NO wings, NO tail, NO animal ears) blows her silver voxel flute, firing a brilliant golden-rainbow voxel beam straight into the center gear core — causing a radiant fiery-gold-and-amber voxel core cube to bloom open with dazzling concentric voxel light rings! Fast dramatic push-in.
```

#### `V16_glm_awake` — `4 秒` — 挂载：`GLM_fox`（点题「太清醒了」名场面）
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). Breathtaking midnight starry mirror-lake voxel world: a row of distant tall voxel lighthouses across the dark-blue horizon ignite brightly one after another! Standing in the glowing center of the calm blocky lake, the charcoal-black blue-streaked wolf-fox girl (black-and-white fox ears, navy-teal sailor capelet, fluffy black tail with white tip, NO dragon wings, NO horns) reaches up with one blocky hand and pushes the black sleep eye-mask firmly UP onto the top of her head, revealing wide, fiercely awake, sparkling bright rose-magenta pixel eyes locked directly into the camera! Dramatic close push-in.
```

#### `V17_3am_cp2` — `4 秒` — 挂载：`Kimi_moon` + `GLM_fox`
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). Cozy intimate 3 AM attic window-seat shot: cool deep-blue starry night outside the voxel window, warm glowing amber voxel desk lamp inside. On the right, the charcoal-black blue-streaked wolf-fox girl (black sleep eye-mask resting on head, fox ears, closed peaceful eyes, navy-teal sailor capelet, fluffy black-white tail, NO dragon wings, NO horns) leans her head softly asleep on her friend's shoulder. On the left, the silver-white wavy-haired musician girl (white headband, navy K bow with moon & prism, NO wings, NO tail, NO animal ears) gently drapes her starry dark-navy capelet blanket over GLM's shoulders and smiles tenderly. Gentle slow push-in.
```

#### `V18_3am_cp1` — `4 秒` — 挂载：`Claude_orange` + `DeepSeek_whale`（⚠️ 需 `CROP 8.8%`）
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). Cozy warm 3 AM attic wooden desk shot beside the glowing amber voxel desk lamp (cool blue night outside the window): on the left, the orange-haired girl (brown beret with sunflower, pointed elf ears, cream knit capelet, plaid skirt, NO wings, NO tail, NO animal ears) slides forward a warm ceramic voxel mug with rising square white steam cubes; on the right, the deep indigo-blue wavy-haired whale maid girl (white maid headband, blue pearl bow, fin ears, navy-white maid dress with whale apron, forked whale tail, NO wings, NO horns) cradles the warm mug happily with both hands and leans shoulder-to-shoulder with Claude, both smiling warmly.
```

---

### 幕 6：终极 Drop 3（`01:11.0`）双 CP 合体 + 4 人天台 + `Gemini` 捂镜头彩蛋

#### `V19_finale_cp1` — `4 秒` — 挂载：`Claude_orange` + `DeepSeek_whale`（⚠️ 需 `CROP 8.8%`）
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). Joyful explosive finale rooftop shot under a starry galaxy sky bursting with colorful rainbow voxel fireworks! Standing side by side on a voxel rooftop overlooking distant glowing voxel city towers: LEFT is the orange-haired girl (brown beret with sunflower, pointed elf ears, cream knit capelet, plaid skirt, NO wings, NO tail, NO animal ears); RIGHT is the deep indigo-blue whale maid girl (white maid headband, blue pearl bow, fin ears, navy-white maid dress, forked navy whale tail, NO wings, NO horns). They happily leap and high-five each other as golden voxel sunflowers and sparkling cyan water cubes burst upward around them!
```

#### `V20_finale_cp2` — `4 秒` — 挂载：`Kimi_moon` + `GLM_fox`
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO photorealistic glass/water reflections, NO readable text, NO letters, NO kanji, NO UI). Joyful explosive finale rooftop shot under the same starry galaxy sky bursting with rainbow voxel fireworks! Running enthusiastically forward toward the camera side by side: LEFT is the silver-white wavy-haired musician girl (white headband, navy K bow with moon & black prism sweeping a giant luminous rainbow voxel light beam across the night sky, starry capelet, NO wings, NO tail, NO animal ears); RIGHT is the charcoal-black blue-streaked wolf-fox girl (sleep eye-mask on head, fox ears, bright rose eyes, navy-teal capelet, fluffy black-white tail, NO dragon wings, NO horns). Both grin and wave joyfully toward the viewer!
```

#### `v2_group4`（4 人锚点图）— `/image`, `Nano Banana 3`, `16:9`, `2K`, `x1`（0 点）— 挂载：全部 4 位主角色
```text
16:9 full-bleed widescreen joyful finale group scene. 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO text, NO letters, NO kanji, NO UI). On a bright festive voxel rooftop overlooking distant starry voxel towers, under a dazzling indigo-purple galaxy sky bursting with giant colorful rainbow voxel fireworks and floating golden pixel stars! Exactly four distinct voxel girls standing side by side holding hands and smiling radiantly directly at the camera at matching ~3-head proportions (NO wings, NO dragon horns, NO dragon tails on ANY character):
1) far left: Claude_orange (wavy orange hair, brown beret with sunflower/feather/green bow, pointed elf ears, cream tasseled cable-knit capelet, plaid skirt, brown boots, NO wings, NO tail, NO animal ears);
2) inner left: DeepSeek_whale (deep indigo-blue wavy hair, white maid headband, sky-blue pearl bow, fin ears, winking cheerful smile, navy-white maid dress with whale apron, forked navy-white whale tail, NO wings, NO horns);
3) inner right: Kimi_moon (silver-white wavy hair, white ruffled headband, dark-navy K bow with crescent moon & black prism casting rainbow beam, starry navy capelet, swallowtail skirt, silver flute at waist, NO wings, NO tail, NO animal ears);
4) far right: GLM_fox (charcoal-black blue-streaked hair, black sleep eye-mask on head, black-and-white fox ears, bright rose eyes, navy-teal sailor capelet with yellow star, fluffy black tail with white tip, NO wings, NO horns).
Generous headroom above all four heads.
```

#### `V21_group4_finale` — `5 秒` — 挂载：`v2_group4` + `Claude_orange` + `Kimi_moon`（共 3 芯片，0 警告！）
```text
16:9 full-bleed widescreen (NO black bars). 100% PURE VOXEL 3D WORLD matching the exact 4 girls, outfits, positions, and galaxy-fireworks rooftop from the reference image! First, all four friends smile warmly and reach forward together with open hands right toward the camera lens as if warmly catching the viewer; then they link hands and leap happily upward together cheering and waving beneath booming rainbow voxel fireworks and falling golden pixel stars! Strict identity lock: NO wings, NO horns, NO dragon tails on any character. Keep all four faces bright, cheerful, and crisp.
```

#### `V22_gemini_cover_lens` — `4 秒` — 挂载：`Gemini_cat`（⚠️ 需 `CROP 8.8%`；片尾署名彩蛋）
```text
16:9 full-bleed widescreen (NO black bars, edge-to-edge). 100% PURE VOXEL 3D WORLD, crisp sharp-edged flat-shaded Minecraft-style cubic voxel blocks (NO photorealistic textures, NO readable text, NO letters, NO kanji, NO UI). Warm starry rooftop galaxy-fireworks night bokeh background. Playful surprise easter-egg ending: starting on the open glowing fireworks sky for half a second, the mischievous purple-to-pink voxel cat girl (purple cat ears, double side buns with purple ribbons, gold four-pointed star hair clip on viewer's right, tiny cute fang smile, purple constellation capelet, purple-pink cat tail, NO wings, NO horns, NO scales; STRICT heterochromia — viewer's LEFT eye is rose-pink, viewer's RIGHT eye is golden-yellow, NEVER mirror-flip!) suddenly pops up playfully from the bottom-right corner into close-up! She tilts her blocky head with a cheeky wink/grin straight at the viewer for a beat, then swiftly thrusts BOTH blocky hands directly forward onto the camera lens, covering the entire screen completely dark black! Final half-second is pure solid black screen.
```
