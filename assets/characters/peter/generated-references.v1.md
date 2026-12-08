# Peter 生成图登记 · v1

2026-10-02。Peter 本轮明确要求“根据这个设定直接生成几张图片”，据此执行本次三张内置 imagegen 生成；这是针对本次请求的直接授权，不修改项目通用流程。新图尚未由 Peter 确认，不表示 Gate 2 整体通过。

两张真人原照仍是 source of truth。三张均为 AI 衍生图，服装与姿态不作为真实事件或外观新证据。完整提示词见 generation-prompts.v1.md；父图原路径与 SHA-256 见 references.md。

## PETER-GEN-01 · v1 · 正面灰西装身份参考候选
- 文件：generated/Peter-main-front.v1.png
- 尺寸：1254 × 1254
- SHA-256：53bd5c90a5c9c4b64459386c645b8b86b2b5c77a94daf959e8424e5f600a2cb3
- 父参考：PETER-REF-01.v1（主身份）+ PETER-REF-02.v1（校园感辅助）；主次未变。
- 依赖：character-bible.v1.md；generation-prompts.v1.md 对应编号。
- 工具：内置 imagegen；未调用 character-refs CLI 或外部 API。
- 审核：已目视检查输出；等待 Peter 对本人相似度及新造型确认；无替代旧版本、无镜头绑定、未上传 LTX。

## PETER-GEN-02 · v1 · 蓝衬衫与藏青开衫校园风
- 文件：generated/Peter-campus.v1.png
- 尺寸：1024 × 1536
- SHA-256：2b1e3e080c1c4ce1e8e5b5e35fc9442de1d32498402e0a5224b1604fada0be5a
- 父参考：PETER-REF-01.v1（主身份）+ PETER-REF-02.v1（校园感辅助）；主次未变。
- 依赖：character-bible.v1.md；generation-prompts.v1.md 对应编号。
- 工具：内置 imagegen；未调用 character-refs CLI 或外部 API。
- 审核：已目视检查输出；等待 Peter 对本人相似度及新造型确认；无替代旧版本、无镜头绑定、未上传 LTX。

## PETER-GEN-03 · v1 · 燕麦色针织衫轻微侧身日常风
- 文件：generated/Peter-date.v1.png
- 尺寸：1024 × 1536
- SHA-256：c9c0c29ff6780da4365e8268a4c1f5c713233549e4f9f99898703e78a3b947c4
- 父参考：PETER-REF-01.v1（主身份）+ PETER-REF-02.v1（校园感辅助）；主次未变。
- 依赖：character-bible.v1.md；generation-prompts.v1.md 对应编号。
- 工具：内置 imagegen；未调用 character-refs CLI 或外部 API。
- 审核：已目视检查输出；等待 Peter 对本人相似度及新造型确认；无替代旧版本、无镜头绑定、未上传 LTX。

## 检查与使用建议

三张均为单人单幅、面部清晰、无字无水印；保留黑发和主要眉眼唇形。第一张最接近原照；第二张为上半身校园搭配；第三张为轻微转身，非标准45°真人参考，针织纹理比细针织设定略粗。未对相似度作量化保证。

建议原照1继续作为 LTX 主身份依据，生成图作为待审核造型参考。若 Peter 选定其中一张作为新视觉锚，另记审批与依赖版本，不自动替换原照。当前存在生成图，旧 ltx-ready.v1.md 中“未生成”仅记录上一轮状态；本文件为后续增量交接。Director 可据本记录更新中央状态，Visual 未更改 PROJECT_STATE.md/WORKFLOW.md。

## 全身照增量 · 2026-10-02

Peter 直接要求生成全身照；内置 imagegen 生成三套穿搭。真人 REF-01 保持身份主依据，Peter-campus.v2 补充修订后的眼神。全身体型和比例为造型可视化提案，未获真人全身照支持，不能当作身高或体型实测；新图未批准，不改变原身份锚。已目视检查：三张均完整露出头发、双手和双鞋，无拼贴或文字。
- PETER-GEN-04.v1：generated/Peter-full-campus.v1.png；SHA-256 4c858cde7124715c509973e288df285cb1fd59040973bb11cb7a125ce5605826；parent：PETER-REF-01.v1 + PETER-GEN-02.v2。
- PETER-GEN-05.v1：generated/Peter-full-commute.v1.png；SHA-256 387a17378afe836cee9e1a91930627c83145a3e1a2c3af7880d998f2b3b56b9a；parent：PETER-REF-01.v1 + PETER-GEN-02.v2。
- PETER-GEN-06.v1：generated/Peter-full-date.v1.png；SHA-256 01123f6be42b92f81d54459f44053cb8532f569c833e66e29c7eff565f02581c；parent：PETER-REF-01.v1 + PETER-GEN-02.v2。
父图哈希沿用 references.md 与 eye-refinement.v2.md；无已绑定镜头，无 LTX 上传。完整提示词追加至 generation-prompts.v1.md。

## 全身比例修订 v2 · 2026-10-02

用户直接要求：7头身、韩剧男主比例。按此设计目标调整三套全身图的头身关系、肩腰线及衣长；不是本人真实体型测量。通过内置 imagegen，输入各自全身 v1 + 真人 REF-01。目视核对完整人物、衣着与身份连续性；约七头身为视觉目标，发量遮住颅顶，不能声称精确测量等于7.00。新图待 Peter 审阅，未自动批准；旧版保留，后续全身造型优先评审 v2，无关联镜头或 LTX 上传。
- PETER-GEN-04.v2：Peter-full-campus.v2.png；SHA-256 9d574c0d9dfb8df68f7db34ebf8b8bef494f4a9be978ffde0b35ffc60d82eba1；父图 v1 SHA-256 4c858cde7124715c509973e288df285cb1fd59040973bb11cb7a125ce5605826；额外主身份父参考 REF-01。
- PETER-GEN-05.v2：Peter-full-commute.v2.png；SHA-256 87e7a521d713ac79299c1ba57040e7efed615a5c9a02ccab77413f6b80509ad4；父图 v1 SHA-256 387a17378afe836cee9e1a91930627c83145a3e1a2c3af7880d998f2b3b56b9a；额外主身份父参考 REF-01。
- PETER-GEN-06.v2：Peter-full-date.v2.png；SHA-256 3064010b4d85bbf8dfce67465d948586655edeae38d2f1ae518b963d59adc189；父图 v1 SHA-256 01123f6be42b92f81d54459f44053cb8532f569c833e66e29c7eff565f02581c；额外主身份父参考 REF-01。

## 日常裤装修订 v3 · 2026-10-02

来源 real：Peter 本轮自述，除西装外，日常穿阔腿运动裤和卫裤。执行：W01 换深炭灰阔腿运动裤，W03 换浅灰阔腿卫裤；W02 西装全身 v2 不变。宽松开口裤脚为本次设计选择，颜色为造型建议。两张 v3 已目视检查：裤管明显放宽、无束脚，完整鞋部可见；脸、七头身方向和姿态整体延续，生成带来少量衣料纹理变化，不保证非裤装区域像素不变。新版待审，不自动授予 Gate 2。
- PETER-GEN-04.v3：generated/Peter-full-campus.v3.png；SHA-256 c73d339c5c8377c62b72f29087498137d138a014024d06edb42bb754c8ff8977；父图 Peter-full-campus.v2.png SHA-256 9d574c0d9dfb8df68f7db34ebf8b8bef494f4a9be978ffde0b35ffc60d82eba1。原身份来源仍为 REF-01。
- PETER-GEN-06.v3：generated/Peter-full-date.v3.png；SHA-256 61ab800667eaebe19e4d0f81ef152e00ebf8be0ece00982ed628c9d67a2eb2b6；父图 Peter-full-date.v2.png SHA-256 3064010b4d85bbf8dfce67465d948586655edeae38d2f1ae518b963d59adc189。原身份来源仍为 REF-01。

## 六张当前图肤质清理 · skin-clean-v1

Peter 根据截图要求全部修去脸部斑点及杂色。使用内置 imagegen，逐张输入各自当前版本。仅对当前六张有效造型做修订，历史版及真人原图保留。已目视检查生成输出：面部肤色更均匀，五官、眼神、服装轮廓和体态整体延续；存在非面部衣料纹理变化，不宣称像素级局部编辑。新图待 Peter 审阅，不改变 Gate 状态或真人身份主锚；未上传 LTX。
- generated/skin-clean-v1/Peter-main-front.skin-clean.v1.png；SHA-256 6f69e5a5a623466f9ce35cb65148fd753f520dc822ebf02ed3066ffeb78d44ad；父图 generated/Peter-main-front.v2.png，SHA-256 fd617113e7a3d2c30f77f9d6553d403bf07d088c376522bbf045920eca4ec872。
- generated/skin-clean-v1/Peter-campus.skin-clean.v1.png；SHA-256 651f2bb4cf773235a408c214b78ca49c77f6e2e6453eddbfa881980ca1f8ab1f；父图 generated/Peter-campus.v2.png，SHA-256 187df2724c3ee513a7430f4308094af1c2c0349636448d1a882546d58f93ff09。
- generated/skin-clean-v1/Peter-date.skin-clean.v1.png；SHA-256 71d9a71b698a05cab5bc959ee1d3b25306e06de6b5964ee4c24e97e81787d0b6；父图 generated/Peter-date.v2.png，SHA-256 5cc44aa8d5f79b324e34a7a7a387baa2db6b506f8e396b475196939f72a97f07。
- generated/skin-clean-v1/Peter-full-campus.skin-clean.v1.png；SHA-256 0f38d29190719f6c53e49fbb893655e68ed465eb0d8db260d13becb7cd24408a；父图 generated/Peter-full-campus.v3.png，SHA-256 c73d339c5c8377c62b72f29087498137d138a014024d06edb42bb754c8ff8977。
- generated/skin-clean-v1/Peter-full-commute.skin-clean.v1.png；SHA-256 09beb93d933b9cb52d5dd82dd928bd44688f4c92b8018bb9350ee7c21af15b2f；父图 generated/Peter-full-commute.v2.png，SHA-256 87e7a521d713ac79299c1ba57040e7efed615a5c9a02ccab77413f6b80509ad4。
- generated/skin-clean-v1/Peter-full-date.skin-clean.v1.png；SHA-256 d62bbf5a778c0773e8f3bcbbf37dbc9c8bce33833dc8c3f82e2d328ca7cb484d；父图 generated/Peter-full-date.v3.png，SHA-256 61ab800667eaebe19e4d0f81ef152e00ebf8be0ece00982ed628c9d67a2eb2b6。


## 2026-10-03：小学 / 初中 / 高中减龄参考 v1

用户明确请求直接生成，共三张。设计目标年龄约 9 / 13 / 16 岁，仅为减龄想象，不代表真实童年照片、真实年龄或真实校服。生成工具：内置 image_gen。状态：已生成并查看，待用户确认相似度；不构成 Gate 2 批准。小学版与初中版年龄区分偏保守，后续可按用户反馈加强。

本批输入参考：assets/characters/peter/references/originals/PETER-REF-01.v1.png
Peter 输入为真实照片。
### Peter primary v1
- 文件：assets/characters/peter/generated/school-ages-v1/Peter-primary.v1.png
- 工具源文件：/Users/zhouyuxuan/.codex/generated_images/01a0fe6e-3f8f-7032-809b-8ec815e739a7/exec-8a88fc22-65ce-4d12-a0ce-565d30b26479.png
- SHA256：0a317ca00106091226447e96eba0318bde31e79e51007dc6cc371c239e26a7da

提示词：
Create a photorealistic age-regressed fictional character portrait based on the person in the supplied reference. This is an imagined younger version, not a real childhood photograph. Preserve recognizable family resemblance through characteristic eye shape and spacing, eyebrow shape, nose structure, mouth shape, and face outline, while plausibly adjusting cheeks, jaw, neck and shoulder development to the target age. Do not simply paste an adult face onto a child body. Age-appropriate child/teen appearance and ordinary school clothing, no adult glamour, no makeup, no lipstick, no jewelry, no adult-coded or revealing wardrobe. Natural clear skin without invented spots or exaggerated airbrushing, natural alert gaze and relaxed slight smile. Plain pale-grey studio background, soft neutral daylight, eye-level camera, complete hair crown and both shoulders, chest-up portrait, one person only, no text, no school emblems, no logos, no collage. Keep the three stages clearly distinct by natural developmental changes, not makeup or exaggerated wrinkles. Subject: younger version of the male in reference. PRIMARY SCHOOL version, approximately 9 years old. A clearly school-age boy with naturally fuller cheeks, small undeveloped jaw and narrower child shoulders, no facial hair; retain his full brows, eye shape, soft rounded nose tip and characteristic full lips without adult sharpness. Short natural black hair, soft light fringe, slightly fluffy not styled or permed. White crewneck cotton T-shirt under a simple navy school sports jacket with light blue trim, zipped to mid-chest. Friendly calm expression.

### Peter junior v1
- 文件：assets/characters/peter/generated/school-ages-v1/Peter-junior.v1.png
- 工具源文件：/Users/zhouyuxuan/.codex/generated_images/01a0fe6e-3f8f-7032-809b-8ec815e739a7/exec-5e9cc25c-8da0-4df3-a919-ef38d16bd42b.png
- SHA256：8e456875584e3574d0b77d1abdc5e1cb527ca075bfcbdab328cafdcbe63f1cb1

提示词：
Create a photorealistic age-regressed fictional character portrait based on the person in the supplied reference. This is an imagined younger version, not a real childhood photograph. Preserve recognizable family resemblance through characteristic eye shape and spacing, eyebrow shape, nose structure, mouth shape, and face outline, while plausibly adjusting cheeks, jaw, neck and shoulder development to the target age. Do not simply paste an adult face onto a child body. Age-appropriate child/teen appearance and ordinary school clothing, no adult glamour, no makeup, no lipstick, no jewelry, no adult-coded or revealing wardrobe. Natural clear skin without invented spots or exaggerated airbrushing, natural alert gaze and relaxed slight smile. Plain pale-grey studio background, soft neutral daylight, eye-level camera, complete hair crown and both shoulders, chest-up portrait, one person only, no text, no school emblems, no logos, no collage. Keep the three stages clearly distinct by natural developmental changes, not makeup or exaggerated wrinkles. Subject: younger version of the male in reference. JUNIOR SECONDARY SCHOOL version, approximately 13 years old. Early-adolescent boy, intermediate between child and older teen, cheeks still softly rounded, jaw beginning to lengthen but not angular, slight narrow adolescent shoulders. Preserve characteristic brows, attentive original-shaped eyes, natural rounded nose tip and full lips. Natural short black hair with a slightly tousled light fringe, not a fashion haircut. White collared polo under a navy school sports jacket with light blue trim. Calm slightly reserved expression.

### Peter senior v1
- 文件：assets/characters/peter/generated/school-ages-v1/Peter-senior.v1.png
- 工具源文件：/Users/zhouyuxuan/.codex/generated_images/01a0fe6e-3f8f-7032-809b-8ec815e739a7/exec-c05c0e6e-b4f6-4ea6-8999-c944ea0b8ba2.png
- SHA256：7dcc17ccf805d5260bdf4832a0c3335b3a9aba5d88a73299e1889ba300906cfb

提示词：
Create a photorealistic age-regressed fictional character portrait based on the person in the supplied reference. This is an imagined younger version, not a real childhood photograph. Preserve recognizable family resemblance through characteristic eye shape and spacing, eyebrow shape, nose structure, mouth shape, and face outline, while plausibly adjusting cheeks, jaw, neck and shoulder development to the target age. Do not simply paste an adult face onto a child body. Age-appropriate child/teen appearance and ordinary school clothing, no adult glamour, no makeup, no lipstick, no jewelry, no adult-coded or revealing wardrobe. Natural clear skin without invented spots or exaggerated airbrushing, natural alert gaze and relaxed slight smile. Plain pale-grey studio background, soft neutral daylight, eye-level camera, complete hair crown and both shoulders, chest-up portrait, one person only, no text, no school emblems, no logos, no collage. Keep the three stages clearly distinct by natural developmental changes, not makeup or exaggerated wrinkles. Subject: younger version of the male in reference. SENIOR SECONDARY SCHOOL version, approximately 16 years old. Older adolescent boy, more defined but still youthful face and natural adolescent shoulders, soft remaining cheek volume, clean shaven. Retain reference identity: dark full eyebrows, attentive original-shaped eyes, natural rounded nose, full lips and rounded-not-pointed chin. Natural black hair with light airy texture and a soft forehead fringe, restrained school grooming. White collared shirt under a navy V-neck knit school sweater, no tie or crest. Calm dependable youthful expression.


## 2026-10-03：三年龄段多角度 v1
每年龄段 6 张（原正脸 + 5 张新增）；按年龄整理/{小学,初中,高中}/Peter/。具体文件、SHA256、原始工具输出和完整提示词见 ../按年龄整理/多角度生成记录.v1.json。所有生成结果已目视检查，未发现明显换脸；保留微小生成差异与侧脸推演的不确定性，待用户确认。
