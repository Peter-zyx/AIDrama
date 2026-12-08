# Cici 参考图与版本登记

## 首批完整生成提示词 · 内置 imagegen

每次输入顺序：REF-02、REF-01、REF-03、REF-04。共用段：

Use case: identity-preserve. Produce one photorealistic single-person character reference portrait of the EXACT SAME woman shown in these four supplied personal photographs. Input 1 (brown hair by the ocean) is PRIMARY FACIAL IDENTITY and hairstyle reference. Input 2 (red-haired car close-up) supplements fine facial features ONLY, do not transfer red hair or its enlarged selfie perspective. Input 3 (black cardigan seated among flowers) and input 4 (brown outfit seated in hanging chair) cross-check identity, smile and hair. Preserve her recognizable soft oval face, cheek volume, naturally tapering but not pointed jaw, original eye shape and spacing and bright attentive gaze, softly shaped brows, original nose and rounded nose tip, soft lip shape and natural slight closed-mouth smile. Do not create a generic actress face; do not enlarge eyes, sharpen chin, narrow nose, age her or make her childlike. Default hair is long chestnut brown with darker roots, soft loose flowing waves and forehead part matching input 1, natural strands around face; NOT burgundy, orange or blonde. Keep natural original skin tone with clean even complexion, subtle fine skin texture, no patchy discoloration, no invented freckles, dark spots or random speckles, no porcelain over-whitening or waxy blur. Understated makeup only, softly rosy lips. Contemporary gentle, lively, refined everyday styling. Plain light neutral grey studio backdrop, soft neutral window-like light, realistic photographic detail. Single person, no text, no collage, no props, no logos. Preserve identity above beauty idealization. 

CICI-GEN-01.v1 追加段：Look CICI-W01: FRONT head-and-shoulders to upper-chest portrait, eye level camera, straight face looking directly at camera, complete hair crown and both shoulders visible with comfortable margin. Pale pink fine-knit cardigan over an ivory crewneck top. Hair falling naturally over shoulders. Relaxed expression and a very gentle closed-mouth smile. This is the main neutral facial reference. Portrait orientation.

CICI-GEN-02.v1 追加段：Look CICI-W02: chest-up portrait, torso turned slightly about 20 degrees, face nearly front toward camera, relaxed natural expression. Cocoa-brown softly draping top with narrow straps and restrained delicate lace neckline, directly inspired by input 1 and input 4. Modest crop and styling as in those photos; no exaggerated cleavage or body reshaping. Keep same brown long soft waves. Complete head and both shoulders visible. Portrait orientation.

CICI-GEN-03.v1 追加段：Look CICI-W03: waist-up portrait, almost front-facing with relaxed shoulders and gentle subtle smile. Black fine-knit short cardigan worn open over a simple ivory dress, restrained neckline decoration and a delicate fine necklace inspired by input 3, no large rhinestone panel. Long chestnut-brown flowing hair consistent with other looks. No body measurements or exaggerated waist proportions; natural upper-body posture. Head and shoulders completely in frame. Portrait orientation.


角色 C02；v1；2026-10-02。Peter 本轮上传四张图用于 Cici 人物包，已逐张目视查看。原文件保持不变，稳定副本位于本目录 references/originals/；Visual 仅在自己负责的角色目录落盘。照片的拍摄时间、历史滤镜与修图状态未知。

| ID | 原文件 | 建议用途与限制 |
| --- | --- | --- |
| CICI-REF-01.v1 | `45070.JPG` | 近脸细节辅助；酒红发色变体；近距离自拍可能影响五官比例 |
| CICI-REF-02.v1 | `45071.JPG` | 建议主身份与默认造型参考；面部较清楚，棕色长卷发；自拍角度仍有透视影响 |
| CICI-REF-03.v1 | `IMG_9518.JPG` | 笑容、黑白层次穿搭和长发体积；面部较小、室内光线复杂 |
| CICI-REF-04.v1 | `45073.JPG` | 棕发长度、卷度及棕色裙装轮廓；俯拍和坐姿，不用于身高体型测量 |

## 原路径与校验

- CICI-REF-01.v1：`/Users/zhouyuxuan/Downloads/45070.JPG` → `references/originals/CICI-REF-01.v1.JPG`；SHA-256 `5fc366a78f7a1c5fff24a84d258234c20d8ef0b4b92de8d607ace8d245558bf0`；无生成父图；未替代其他版本。

- CICI-REF-02.v1：`/Users/zhouyuxuan/Downloads/45071.JPG` → `references/originals/CICI-REF-02.v1.JPG`；SHA-256 `5941c199df65fab7c5d863f2c5ed5ded5be6ade91eb2fbc7ee03736f579a55ee`；无生成父图；未替代其他版本。

- CICI-REF-03.v1：`/Users/zhouyuxuan/Downloads/IMG_9518.JPG` → `references/originals/CICI-REF-03.v1.JPG`；SHA-256 `5a0a9d8d3f582b133f74eca5e6db3dd6a552bb5ae1fcbc5c7830d6c818fe8d1d`；无生成父图；未替代其他版本。

- CICI-REF-04.v1：`/Users/zhouyuxuan/Downloads/45073.JPG` → `references/originals/CICI-REF-04.v1.JPG`；SHA-256 `44d95071a4708ca287a226ed89ae63df1e5258630a65c8672c4a5aebf56dae11`；无生成父图；未替代其他版本。

## 来源账本与审批
- C02-IDENTITY / real：四张提交照片中的可见面部特征。观察结果有角度与光线限制，不能推断国籍、真实性格、精确年龄或自然瞳色。
- C02-HAIR / real：REF-01 酒红调、REF-02/04 棕色、REF-03 深红棕调均可见；先保留差异，不判定为同一天的固有发色。默认发色是造型选择，待 Peter 决定。
- C02-W01/W02/W03 / dramatized：由照片中粉色针织、棕色蕾丝、黑白搭配衍生的三套新造型提案，未声称是历史穿搭。
- C02-MARKS：REF-01 可见面颊与下唇下方小点状标记；部分其他照片有相似位置细节，但分辨率不足，不把其作为必须生成的痣，不擅自添加同样的点。Peter 先前去斑要求针对自己的生成图，未自动等同于 Cici 永久特征删除授权。
- 当前状态：独立 Cici 角色准备由本轮请求授权；未批准主身份参考、新解释或造型；不等于 EP01 或 Gate 1/2 已通过。Director 在依赖制作前记录适用范围；中央状态未由 Visual 修改。

## 参考图制作方案
1. 正面头肩主参考：优先真实 REF-02，REF-01 辅助细节；新制作时眼平视线，完整发顶、双肩，浅灰背景，乳白内搭与淡粉开衫，不使用拼贴。生成正面角度只是待审重建，不能当成新真人证据。
2. 轻微转身胸像：沿用同一身份主图与同一发色，棕色柔软面料造型，验证脸部转角；目前缺标准真人侧面，不把合成侧脸当测量。
3. 黑白造型上半身：参考 REF-03 的开衫层次，保留真实体积与肩颈关系。没有站立全身照，不固定七头身、身高、腰臀比例或腿长。

使用 character-refs 的手动锚点/版本原则，未调用其导入、new、gen、check 或确认流程。任何主锚、发色或解释变更均需登记新版本；标记依赖参考过期而不是删除。无镜头绑定，无 LTX 资产创建。

## 第一批生成图 · 2026-10-02

Peter 回复“可以 生成”，同意按上一轮 character-pack.md v1 方案生成；本轮采用棕色长卷发及三套服装。此为方案执行授权，不是对尚未看到的生成图相似度的批准，亦不自动放行其他集数阶段。

内置 imagegen；每张都直接引用 REF-02（主身份/发型）+ REF-01（面部辅助）+ REF-03/04（交叉核对和造型），输入哈希见前文，不用第一张生成图递推身份。
- CICI-GEN-01.v1：generated/Cici-main-pink.v1.png；SHA-256 89068c391992b7b42567eba9d0b1d605dd5ffbff6da05f2d1689d2783ac3e2c5。
- CICI-GEN-02.v1：generated/Cici-cocoa.v1.png；SHA-256 e8eea634ddab33cf12c56a6848c7fe1fccdef0a076c9f3a0277aa9269912c18a。
- CICI-GEN-03.v1：generated/Cici-black-ivory.v1.png；SHA-256 763186aab97accc52ca6a34c5c62a58fb072feea8b68b757d18528036b405fa0。

已目视检查：单人、棕色长发、完整发顶、三套服装区分清楚。第一张仍有轻微侧头，并非几何标准正面；前两张为胸像、第三张更宽上半身。生成结果保留部分源照位置的小点状标记，不宣称完全去痣或无斑。图像为待审衍生参考，不替代真人原照；无已绑定镜头、无上传 LTX、无已创建 Element。新图审批待 Peter。


## 2026-10-03：小学 / 初中 / 高中减龄参考 v1

用户明确请求直接生成，共三张。设计目标年龄约 9 / 13 / 16 岁，仅为减龄想象，不代表真实童年照片、真实年龄或真实校服。生成工具：内置 image_gen。状态：已生成并查看，待用户确认相似度；不构成 Gate 2 批准。小学版与初中版年龄区分偏保守，后续可按用户反馈加强。

本批输入参考：assets/characters/cici/generated/Cici-main-pink.v1.png
Cici 输入为此前基于真实照片生成的粉色角色参考，属衍生图；原始照片仍是身份事实来源，不把衍生图当作本人原片。本批头发仍呈棕色，未完全达到提示词的近黑目标。
### Cici primary v1
- 文件：assets/characters/cici/generated/school-ages-v1/Cici-primary.v1.png
- 工具源文件：/Users/zhouyuxuan/.codex/generated_images/01a0fe6e-3f8f-7032-809b-8ec815e739a7/exec-bf30793c-1043-45d3-91e6-6257a1661042.png
- SHA256：3f07644f81dfc47e50e5944d44ae45d6a4342ad7d1669694b023dbf2dc210eb1

提示词：
Create a photorealistic age-regressed fictional character portrait based on the person in the supplied reference. This is an imagined younger version, not a real childhood photograph. Preserve recognizable family resemblance through characteristic eye shape and spacing, eyebrow shape, nose structure, mouth shape, and face outline, while plausibly adjusting cheeks, jaw, neck and shoulder development to the target age. Do not simply paste an adult face onto a child body. Age-appropriate child/teen appearance and ordinary school clothing, no adult glamour, no makeup, no lipstick, no jewelry, no adult-coded or revealing wardrobe. Natural clear skin without invented spots or exaggerated airbrushing, natural alert gaze and relaxed slight smile. Plain pale-grey studio background, soft neutral daylight, eye-level camera, complete hair crown and both shoulders, chest-up portrait, one person only, no text, no school emblems, no logos, no collage. Keep the three stages clearly distinct by natural developmental changes, not makeup or exaggerated wrinkles. Subject: younger version of the female in reference. PRIMARY SCHOOL version, approximately 9 years old. A clearly school-age girl with fuller cheeks, a softly rounded child jaw and narrow child shoulders; preserve her distinct eye shape and spacing, soft brows, small naturally rounded nose and lip outline without enlarging eyes. Natural dark brown almost-black hair, simple neat low ponytail, loose wisps by forehead, no dyed hair or styled adult waves. White crewneck cotton T-shirt under a simple navy school sports jacket with light blue trim, zipped to mid-chest. Gentle bright expression.

### Cici junior v1
- 文件：assets/characters/cici/generated/school-ages-v1/Cici-junior.v1.png
- 工具源文件：/Users/zhouyuxuan/.codex/generated_images/01a0fe6e-3f8f-7032-809b-8ec815e739a7/exec-0dff3721-0389-4f8a-9f7e-86ecc935b3f3.png
- SHA256：8f6b636556e5d984c2bec21ba3d94ed43212467dd7a6d099cf2abb9e10dab0d8

提示词：
Create a photorealistic age-regressed fictional character portrait based on the person in the supplied reference. This is an imagined younger version, not a real childhood photograph. Preserve recognizable family resemblance through characteristic eye shape and spacing, eyebrow shape, nose structure, mouth shape, and face outline, while plausibly adjusting cheeks, jaw, neck and shoulder development to the target age. Do not simply paste an adult face onto a child body. Age-appropriate child/teen appearance and ordinary school clothing, no adult glamour, no makeup, no lipstick, no jewelry, no adult-coded or revealing wardrobe. Natural clear skin without invented spots or exaggerated airbrushing, natural alert gaze and relaxed slight smile. Plain pale-grey studio background, soft neutral daylight, eye-level camera, complete hair crown and both shoulders, chest-up portrait, one person only, no text, no school emblems, no logos, no collage. Keep the three stages clearly distinct by natural developmental changes, not makeup or exaggerated wrinkles. Subject: younger version of the female in reference. JUNIOR SECONDARY SCHOOL version, approximately 13 years old. Early-adolescent girl with natural soft cheeks and developing facial length, not adult makeup or a glamorized face. Preserve recognizable eye shape and spacing, brows, nose and lips. Natural dark brown nearly black hair, simple shoulder-length straight hair tucked neatly behind one ear, no dyed adult waves. White collared polo under a navy school sports jacket with light blue trim. Quiet attentive expression.

### Cici senior v1
- 文件：assets/characters/cici/generated/school-ages-v1/Cici-senior.v1.png
- 工具源文件：/Users/zhouyuxuan/.codex/generated_images/01a0fe6e-3f8f-7032-809b-8ec815e739a7/exec-b907e1af-a8bb-4d94-b626-1749aaeb1d64.png
- SHA256：e20594b2489864a6a529ed4f9182f254a1c0fc5806564786cc78b92afe5517f2

提示词：
Create a photorealistic age-regressed fictional character portrait based on the person in the supplied reference. This is an imagined younger version, not a real childhood photograph. Preserve recognizable family resemblance through characteristic eye shape and spacing, eyebrow shape, nose structure, mouth shape, and face outline, while plausibly adjusting cheeks, jaw, neck and shoulder development to the target age. Do not simply paste an adult face onto a child body. Age-appropriate child/teen appearance and ordinary school clothing, no adult glamour, no makeup, no lipstick, no jewelry, no adult-coded or revealing wardrobe. Natural clear skin without invented spots or exaggerated airbrushing, natural alert gaze and relaxed slight smile. Plain pale-grey studio background, soft neutral daylight, eye-level camera, complete hair crown and both shoulders, chest-up portrait, one person only, no text, no school emblems, no logos, no collage. Keep the three stages clearly distinct by natural developmental changes, not makeup or exaggerated wrinkles. Subject: younger version of the female in reference. SENIOR SECONDARY SCHOOL version, approximately 16 years old. Older adolescent girl, softly defined oval face with youthful cheek volume, unmistakably teenage and not an adult fashion model. Preserve recognizable eyes, soft brows, nose and gentle lip shape. Natural dark brown nearly black hair, simple straight hair below shoulders with natural slight bend at ends, parted forehead with light face-framing strands, no dyed brown waves or adult styling. White collared shirt under a navy V-neck knit school sweater, no jewelry, no tie, no crest. Gentle lively natural expression.


## 2026-10-03：小学 Cici 高马尾修订 v2
用户要求：小学的 Cici 梳高马尾。使用内置 image_gen / identity-preserve 编辑；输入 generated/school-ages-v1/Cici-primary.v1.png，输出 generated/school-ages-v1/Cici-primary-high-ponytail.v2.png。已查看：高扎点与马尾可见，保留原图脸部、校服和构图；旧版保留。减龄想象，非真实童年照片。仅此版本发型按用户要求更新，不代表其他版本或 Gate 2 已批准。

提示词：
Use case: identity-preserve. Edit this exact primary-school Cici portrait. Change ONLY the hairstyle from a low ponytail to a clearly HIGH PONYTAIL, tied near the upper back/crown of the head with a simple discreet dark hair elastic. The lifted ponytail should be visibly rising from the high tie point and falling naturally behind one side of her head. Keep a few soft natural forehead wisps. Preserve her exact recognizable face, eye shape and spacing, nose, lips, expression, child age approximately 9, head angle, brown hair color, skin, navy/light-blue school sports jacket, white T-shirt, crop, pale grey studio background and soft lighting. Ordinary neat schoolgirl grooming, natural hair volume, no oversized bow, no jewelry, no makeup, no text. One single photo.

SHA256: 88ceaf3a339a1d206bbad8ae486030d8fabf789ab3470205c7260d3052bd5f88


## 2026-10-03：小学 Cici 比例修订 v3
用户反馈头太大；本次调整小学高马尾版本，缩小头相对肩部的视觉比例、减少头顶蓬松量并拉远为上半身构图。工具：内置 image_gen。输入：generated/school-ages-v1/Cici-primary-high-ponytail.v2.png。输出：generated/school-ages-v1/Cici-primary-balanced.v3.png。已查看：头肩比例较上一版改善，高马尾及校服保留。提示词中的 15% 是设计目标，并非测量结果。仍为减龄想象，待用户审阅；旧版保留。

提示词：
Use case: identity-preserve. Edit the supplied primary-school Cici portrait to correct the oversized head relative to the shoulders and torso. Make the entire head including skull, face and hair approximately 15 percent smaller relative to her unchanged shoulder width, keeping facial internal proportions and recognizable identity intact. Adjust the neck connection anatomically and naturally, not a pasted small head. Slightly pull the camera back to a natural upper-body school portrait with both shoulders fully visible and more upper torso, eye-level normal portrait lens without selfie distortion. She remains an approximately 9-year-old child with age-appropriate natural proportions, not adult fashion proportions. Preserve her HIGH PONYTAIL tied at the upper back of the head, but reduce excessive crown puffiness to a neat natural schoolgirl hair volume. Preserve brown hair color, original eyes nose mouth face shape expression and skin appearance, navy/light-blue zip school tracksuit over white T-shirt, pale grey background and soft lighting. No makeup, no text, no accessories, one person. The requested visible change is a smaller head-to-shoulder ratio and balanced natural child proportions.

SHA256: cc3be1221bfc16b0c21dcc271e8ee03d971329aedc6e5b0522cbc1ad8be752ed


## 2026-10-03：三年龄段正脸参考 v1
用户要求各时期像 Peter 一样正脸。本批分别编辑小学、初中、高中三张，内置 image_gen；已目视检查头部朝向、平视与双肩。小学保留高马尾及调整过的比例。年龄仍是想象设定；图像待用户审阅，不代表 Gate 2 批准。旧图保留。


### primary
输入：generated/school-ages-v1/Cici-primary-balanced.v3.png
输出：generated/school-front-v1/Cici-primary-front.v1.png
工具原图：/Users/zhouyuxuan/.codex/generated_images/01a0fe6e-3f8f-7032-809b-8ec815e739a7/exec-1d95ac7b-cac3-4978-87c1-74fd2e48405a.png
SHA256：d91085d507190731b0b33fa50d7573fd9f483505af8f8c56ebdb6f28e5e5d2e4
提示词：Use case: identity-preserve. Convert this exact Cici age-stage reference into a straight-on formal frontal character photograph. Head perfectly upright, no lateral tilt, no head turn, no looking down, camera at eye level. Nose bridge and philtrum on vertical centerline, both eyes on a horizontal line, shoulders level and square to camera. Preserve natural facial asymmetry and recognizable eye/nose/lip/face shapes; do not invent a different person. Natural tiny closed-mouth smile, looking directly into lens. Balanced realistic head-to-shoulder proportions, not oversized head. Centered chest-up composition with both full shoulders visible, full hair crown with headroom, pale grey studio background, soft even light, photorealistic natural skin. Preserve reference hair color and school clothing. Single person single image, no text, no collage, no makeup, no jewelry. PRIMARY SCHOOL approximately age 9. Retain the high ponytail and modest hair volume and smaller balanced head-to-shoulder ratio of input. Navy sports school jacket with light blue panels over white T-shirt.


### junior
输入：generated/school-ages-v1/Cici-junior.v1.png
输出：generated/school-front-v1/Cici-junior-front.v1.png
工具原图：/Users/zhouyuxuan/.codex/generated_images/01a0fe6e-3f8f-7032-809b-8ec815e739a7/exec-2c91492b-014f-4589-8ee9-7f75be55629a.png
SHA256：456a3277a694d8c4183d1309fb1cb979cd53d25472a080d274cb98b1e7693c64
提示词：Use case: identity-preserve. Convert this exact Cici age-stage reference into a straight-on formal frontal character photograph. Head perfectly upright, no lateral tilt, no head turn, no looking down, camera at eye level. Nose bridge and philtrum on vertical centerline, both eyes on a horizontal line, shoulders level and square to camera. Preserve natural facial asymmetry and recognizable eye/nose/lip/face shapes; do not invent a different person. Natural tiny closed-mouth smile, looking directly into lens. Balanced realistic head-to-shoulder proportions, not oversized head. Centered chest-up composition with both full shoulders visible, full hair crown with headroom, pale grey studio background, soft even light, photorealistic natural skin. Preserve reference hair color and school clothing. Single person single image, no text, no collage, no makeup, no jewelry. JUNIOR SECONDARY SCHOOL approximately age 13. Preserve shoulder-length straight brown hair tucked behind one ear, no ponytail. Navy light-blue sports school jacket over white collared polo. Pull camera back enough to show full shoulder width and upper torso; reduce oversized head-to-shoulder impression from input, naturally proportioned early adolescent.


### senior
输入：generated/school-ages-v1/Cici-senior.v1.png
输出：generated/school-front-v1/Cici-senior-front.v1.png
工具原图：/Users/zhouyuxuan/.codex/generated_images/01a0fe6e-3f8f-7032-809b-8ec815e739a7/exec-628a2b6e-ab38-4d80-8a2f-e75af879ae63.png
SHA256：ea73f14d8f4991223fc222979f496481843667f6be02f452878e50d091030535
提示词：Use case: identity-preserve. Convert this exact Cici age-stage reference into a straight-on formal frontal character photograph. Head perfectly upright, no lateral tilt, no head turn, no looking down, camera at eye level. Nose bridge and philtrum on vertical centerline, both eyes on a horizontal line, shoulders level and square to camera. Preserve natural facial asymmetry and recognizable eye/nose/lip/face shapes; do not invent a different person. Natural tiny closed-mouth smile, looking directly into lens. Balanced realistic head-to-shoulder proportions, not oversized head. Centered chest-up composition with both full shoulders visible, full hair crown with headroom, pale grey studio background, soft even light, photorealistic natural skin. Preserve reference hair color and school clothing. Single person single image, no text, no collage, no makeup, no jewelry. SENIOR SECONDARY SCHOOL approximately age 16. Preserve long straight brown hair below shoulders with slight natural bend at ends, no ponytail, white collared shirt beneath navy V-neck school sweater. Pull camera back enough to show both full shoulders and upper torso, balanced natural teenage head-to-shoulder ratio.


## 2026-10-03：三年龄段多角度 v1
每年龄段 6 张（原正脸 + 5 张新增）；按年龄整理/{小学,初中,高中}/Cici/。具体文件、SHA256、原始工具输出和完整提示词见 ../按年龄整理/多角度生成记录.v1.json。所有生成结果已目视检查，未发现明显换脸；保留微小生成差异与侧脸推演的不确定性，待用户确认。
