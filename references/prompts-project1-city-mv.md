# 项目一提示词全集：《把回忆拼好给你》9:16 都市光影 + 体素叙事 MV

> **规格**：Google Flow `Omni 1.2 Flash`，`9:16` 竖屏，`720p`，`x1`，有声（环境音 ON，`No music, no subtitles`）。音频母带 `182.834s`（约 141 BPM）。
> **⚠️ 历史踩坑警示（复用前必读！）**：
> 1. **写实反光拖糊体素**：本片早期使用 `realistic reflections, wet specular surfaces`，实测不如 100% 纯体素锐利稳定（详见 [experience-playbook.md](experience-playbook.md)）。
> 2. **角色名漏成招牌字**：`S02a_v1` 曾把 `GPT_dragon` 画成地铁站灯牌；下面最终版已统一加 `All signs show only pictogram icons, no letters or words`。
> 3. **4 芯片直挂会报 `(!)`**：下面旧分镜表标注 `挂角色：全部四个` 的镜头，**实际执行时请改用「0 点 `Nano Banana 3` 4 人锚点图 + 2 个主要角色」（共 3 芯片）**，避免出现 `S04_v1` 丢人和长错耳朵的事故！

---

## 一、通用 STYLE 与角色代称（`S03–S30` 末尾拼接）

```text
STYLE = Refined Minecraft-style 3D voxel world and characters, boxy cube heads with flat pixel-art faces, realistic reflections, contact shadows, indirect light, shallow depth of field. All signs and screens show only pictogram icons, no letters or words. No music, no subtitles.
```

- `DR` = `the silver-haired dragon girl (white curved horns, lavender dragon wings, thick white scaled tail, cream Chinese-knot hoodie, grey skirt, the tallest)`
- `WH` = `the whale maid girl (deep indigo hair, white maid headband, blue bow, fin ears, blue-and-white maid dress, forked navy whale tail, NO wings)`
- `OR` = `the orange-haired girl (brown beret with sunflower, pointed elf ears, cream knit capelet, plaid skirt, no wings, no tail)`
- `CT` = `the purple cat girl (purple cat ears, double buns, gold star clip, purple constellation capelet, purple-pink cat tail, NO wings, viewer's left eye rose-pink, right eye gold)`

---

## 二、精修重拍开场镜（`S01` / `S02a_v2` / `S02b_v2` / `S02c`）

### `S01` — `8 秒` — 挂载：`GPT_dragon`
```text
9:16 vertical cinematic shot. Entire world is refined Minecraft-style 3D voxel: modern East Asian city just after rain at blue-grey dusk, elevated concrete viaduct overhead where a voxel commuter train rushes past left to right, wet voxel asphalt with realistic puddle reflections, glass subway exit on the right. Camera starts tracking the passing train, then tilts down and settles on the subway exit. A cute voxel girl with a boxy cube head and flat pixel-art face walks out of the exit alone: long silver-white blocky hair, two curved white dragon horns, white Chinese-knot tassel hair clip, sleepy lavender pixel eyes, cream oversized hoodie with a silver Chinese knot emblem, grey pleated skirt, white sneakers, two small pale-lavender dragon wings folded shyly, thick white scaled dragon tail. She drags a white voxel suitcase, stops, looks down at a phone navigation map, a little lost, tail tip twitching. Realistic glass reflections, wet specular surfaces, soft contact shadows, shallow depth of field. Sound: train rumble passing overhead, light dripping rain, suitcase wheels rolling on wet pavement, distant city hum. No music, no text, no subtitles.
```

### `S02a_v2` — `4 秒` — 挂载：`GPT_dragon`（缺角鲸鱼挂件蓝伞入镜）
```text
9:16 vertical shot, rainy blue-grey refined Minecraft-style voxel city street outside a glass subway exit, light rain. The silver-haired dragon girl with white horns, lavender wings and white scaled tail stands alone beside her white voxel suitcase, looking at her phone. A blue umbrella slides in from the upper right corner and covers her head; the hand holding it enters from the right edge wearing a puffy blue sleeve with a white frilled cuff. A SMALL blue whale-shaped pendant, clearly missing one corner (chipped notch), swings from the umbrella handle in sharp focus. She looks up in surprise, wings twitching. The umbrella holder's face stays off-screen. All signs in the background show only simple arrow and pictogram icons, no letters or words anywhere. Sound: rain on pavement changing to rain pattering on umbrella fabric, soft pendant clink. No music, no text.
```

### `S02b_v2` — `4 秒` — 挂载：`DeepSeek_whale`（背景清空避免未挂角色乱画）
```text
9:16 vertical medium close-up, same rainy blue-grey voxel street outside the glass subway exit. Under a blue umbrella, the whale maid girl leans in from the right side of frame and peeks out with a big cheerful wink and grin toward someone just off-screen left. Her forked navy-and-white whale tail swings happily behind her; she has NO wings, NO scales, NO horns. A small chipped blue whale pendant swings from the umbrella handle. Background is empty wet street with soft bokeh lights, no other people. All signs show only pictogram icons, no words. Sound: rain on umbrella, one cheerful girl's voice saying "Found you!" exactly once. No music, no text.
```

### `S02c` — `4 秒` — 挂载：`Claude_orange` + `Gemini_cat`
```text
9:16 vertical shot, rainy blue-grey refined Minecraft-style voxel street, slightly farther down the sidewalk from a glass subway exit, light rain. Two friends stand together under a shop awning and wave excitedly toward the camera: on the left, the orange-haired girl with brown beret, sunflower clip, cream knit capelet and plaid skirt, waving with one hand while holding an orange flower journal; on the right, the purple cat girl with cat ears, double buns, purple constellation capelet and purple-pink cat tail, jumping slightly and waving both hands, her tail swishing. Neither has wings. The cat girl's left eye (viewer's left) is rose-pink, right eye gold. Gentle rain bokeh, wet reflections. All signs show only icons, no words. Sound: rain on awning, two cheerful voices calling "Over here!", footsteps on wet pavement. No music, no text.
```

---

## 三、正片分镜生成单（`S03–S30`，末尾需拼 `+ STYLE`）

### 第 1 批（首尾呼应重逢镜 + 同居日常）
- **`S24` | 5 秒 | `GPT_dragon`**
  `9:16. Three years later. Rainy blue-grey voxel city street under an elevated train viaduct, glass subway exit on the right, same composition as the opening. DR walks out of the exit dragging a white voxel suitcase, stops; a raindrop lands on her cheek; distant fireworks bloom in the sky and reflect in her lavender eyes as she looks up. Sound: rain, distant fireworks boom, suitcase wheels.`
- **`S25` | 5 秒 | `GPT_dragon, DeepSeek_whale`**
  `9:16. Same rainy street outside the glass subway exit. A blue umbrella slides in from the upper right and covers DR (standing left); a small blue whale pendant patched with one white voxel cube swings in focus first; then WH peeks out from under the umbrella on the right with a gentle grin. DR's face changes from stunned to a big smile. Sound: rain on umbrella fabric, a soft gasp.`
- **`S26` | 7 秒 | 4 人（建议改锚点图 + 2 角色）**
  `9:16. Same rainy street outside the subway exit, rain easing, warm light breaking through. DR (center) and WH (right, holding the blue umbrella) stand together; OR walks in from the left smiling with teary eyes; CT runs in and leaps into DR's arms; DR wraps both lavender wings around her friends in a group hug. Sound: rain, laughter, happy sobbing.`
- **`S03` | 8 秒 | 4 人（建议改锚点图 + 2 角色）**
  `9:16. Moving day in a sunny shared apartment living room, warm morning light through blinds, cardboard boxes everywhere. WH carries a big box, trips over her own whale tail and stumbles; DR quickly steadies the box with both hands, wings flaring in surprise; OR stands near the door ticking a moving checklist on a clipboard; CT pops her head out of an open cardboard box, cat ears first. Sound: box thud, squeak, giggles, tape ripping.`
- **`S04` | 7 秒 | 4 人（建议改锚点图 + 2 角色）**
  `9:16. Small apartment dining table at noon, faint smoke drifting from a stove in the background. On the table: takeaway boxes and four mugs side by side — a white dragon-horn mug, an orange mug, a blue whale mug, a purple star mug. Four pairs of chopsticks reach at once for the last piece of fried chicken; CT and WH tug it between them, DR freezes mid-reach, OR laughs. Sound: chopsticks clacking, sizzling, laughter.`
- **`S05` | 8 秒 | 4 人（建议改锚点图 + 2 角色）**
  `9:16. Night summer-festival shopping street with paper lanterns and glowing icon signs, camera tracking behind the four friends walking. Fireworks burst overhead lighting them up; OR, WH and CT keep walking while looking up; DR steps back two steps and raises a white camera to photograph them; CT glances back over her shoulder at DR. Sound: festival crowd, fireworks boom, camera shutter.`
- **`S06` | 8 秒 | 4 人（建议改锚点图 + 2 角色）**
  `9:16. Festival street at night, short orbiting camera. WH and OR chase each other holding ice cream cones; DR is pushed onto a voxel dance machine and dances awkwardly; CT secretly raises her phone toward DR, smiling. Sound: arcade beeps, laughter, festival ambience.`

### 第 2 批（黄昏回忆与手账伏笔）
- **`S07` | 8 秒 | 4 人（建议改锚点图 + 2 角色）**
  `9:16. The four friends ride bicycles across a city bridge at golden dusk, side tracking camera. As they pass a large shop glass window, its reflection briefly shows CT turning to photograph DR with her phone while DR rides on unaware. Sound: bicycle bells, wind, chain clicking.`
- **`S08` | 7 秒 | 4 人（建议改锚点图 + 2 角色）**
  `9:16. City apartment rooftop at golden hour, skyline behind. OR, WH and CT lean together by the railing laughing and posing; DR steps back two steps behind a white camera, raises it to her eye; a bright white camera flash fills the frame at the end. Sound: wind, laughter, shutter click.`
- **`S09` | 9 秒 | 4 人（建议改锚点图 + 2 角色）**
  `9:16. Evening living room lit by a projector showing a simple floor-plan icon on the wall. CT excitedly gestures at the projection; OR sketches rooms in an orange flower journal on the sofa; WH has fallen asleep curled on the sofa with her whale tail hanging off; DR quietly drapes a blanket over WH. Warm lamp light. Sound: projector hum, soft snoring, pencil scratching.`
- **`S10` | 8 秒 | `Claude_orange`**
  `9:16. Top-down close-up of an orange flower journal on a wooden table. A pencil sketch of four friends seen from behind; a circle drawn around next summer's festival date as a pictogram. Four different hands add stamps one after another: a white dragon-claw stamp (white hoodie sleeve), an orange flower (cream knit sleeve), a blue whale (blue puffy sleeve with white cuff), a purple star (purple frilled cuff). The orange-haired girl's face briefly peeks in at the end smiling. Sound: stamp thuds, paper rustle.`
- **`S11` | 8 秒 | 4 人（建议改锚点图 + 2 角色）**
  `9:16. Living room afternoon. OR opens an acceptance-letter envelope, CT reads a job offer on her phone, WH holds up a train ticket home; DR claps happily for them, then her smile slowly fades while the others celebrate. Sound: paper rustling, cheers, clapping that slows down.`
- **`S12` | 9 秒 | `GPT_dragon`**
  `9:16. Night living room, DR alone under a single lamp; her wing tips droop. She slowly lines up four mugs neatly on the table — white dragon-horn, orange, blue whale, purple star — then pauses and stares at them in silence. Sound: soft ceramic clinks, clock ticking.`

### 第 3 批（修复鲸鱼挂件与告别）
- **`S13` | 7 秒 | `GPT_dragon, DeepSeek_whale`**
  `9:16. Seaside street in light drizzle on a last outing. WH hands her blue umbrella to DR; close-up of DR's hands pressing a small white voxel cube into the chipped missing corner of the blue whale pendant hanging from the handle, repairing it, then she holds it up proudly. Sound: drizzle, small click, waves.`
- **`S14` | 7 秒 | 4 人（建议改锚点图 + 2 角色）**
  `9:16. Inside a bright photo-sticker booth. The four squeeze together for a photo; WH's whale tail swings and pushes DR almost out of frame so only half of her face and one white horn remain at the edge; everyone bursts out laughing as the flash fires. Sound: booth countdown beeps, flash, laughter.`
- **`S15` | 8 秒 | `Claude_orange`**
  `9:16. OR sits alone by a night train window holding an orange mug and her flower journal; the window reflection overlays distant fireworks blooming over the city; the seat next to her is empty. Sound: train rumble, faint fireworks.`
- **`S16` | 8 秒 | `Gemini_cat, GPT_dragon, DeepSeek_whale`**
  `9:16. Old shopping street at dusk. CT walks away carrying a purple star mug, stops, looks back once with a small smile and waves; in the foreground DR and WH stand side by side watching her go. Sound: footsteps, distant traffic.`
- **`S17` | 7 秒 | `GPT_dragon, DeepSeek_whale`**
  `9:16. Train station platform. DR hands the blue umbrella with the repaired whale pendant (white patch visible) back to WH; WH hugs it, holding a blue whale mug, steps onto the train and waves through the door; DR alone pushes her suitcase cart away down the platform. Sound: station chime, train doors closing.`
- **`S18` | 7 秒 | `GPT_dragon`**
  `9:16. Neighborhood convenience store at night, cool white light. DR picks four bento boxes from the shelf, pauses, puts three back one by one, then sits alone at the window counter with one bento, rainy street outside. Sound: fridge hum, door chime.`

### 第 4 批（空屋回忆拼合）
- **`S19` | 4 秒 | `GPT_dragon`**
  `9:16. Empty apartment before moving out, slanted light through blinds across a bare floor; an empty shelf holds only one white dragon-horn mug; DR stands still and picks it up. Sound: silence, faint birds.`
- **`S20` | 8 秒 | `GPT_dragon`**
  `9:16. Empty room, DR sits on the floor scrolling through photos on a tablet (screen shows only blurred photo thumbnails); a small purple star icon notification pops up; she taps it and her eyes widen. Sound: soft notification chime, taps.`
- **`S21` | 8 秒 | `GPT_dragon`**
  `9:16. Handheld phone home-video look, slightly shaky, warm. Quick moments of DR filmed secretly by a friend: draping a blanket over someone, fixing a blue whale pendant, photographing fireworks with her white camera; then she notices the phone and shyly raises her hand to block the lens. Sound: phone video ambience, an off-screen giggle.`
- **`S22` | 7 秒 | `GPT_dragon`**
  `9:16. Close-up of DR in the empty room; one teardrop falls onto the tablet screen; the whole room shatters into floating voxel cubes; the cubes reassemble one by one into a sunflower, a whale, a star and a dragon wing, then fly into a bright white light. Sound: glass chime, whoosh.`
- **`S23` | 7 秒 | `GPT_dragon`**
  `9:16. DR hands over apartment keys at the doorway and walks away with her white suitcase; then close-up of an orange flower journal flipping through calendar pages: the first two years show empty circles, the third year shows four glowing stamps — claw, flower, whale, star. Sound: keys jingling, pages flipping.`

### 第 5 批（天台重聚终章）
- **`S27` | 6 秒 | 4 人（建议改锚点图 + 2 角色）**
  `9:16. City rooftop at golden hour, small wooden table. The four take worn old mugs out of their bags — white dragon-horn, orange, blue whale, purple star, with chips and scratches — and clink them together. Sound: ceramic clink, wind, cheers.`
- **`S28` | 6 秒 | 4 人（建议改锚点图 + 2 角色）**
  `9:16. Rooftop at golden hour. DR sets her white camera on a tripod and presses the self-timer (red light blinking), then habitually steps back out of the shot; OR, WH and CT reach out their hands toward her; she runs into the group. Sound: timer beeps, footsteps.`
- **`S29` | 4 秒 | 4 人（建议改锚点图 + 2 角色）**
  `9:16. The four pose in front of the camera on the rooftop; WH carefully tucks her whale tail in, CT accidentally steps on it, and everyone topples sideways laughing. Sound: yelp, laughter.`
- **`S30` | 3 秒 | 4 人（建议改锚点图 + 2 角色）**
  `9:16. Bright golden-hour rooftop: all four friends laughing together in a full group photo, arms around each other, the dragon girl in the middle; a white camera flash bursts. Sound: shutter click.`
