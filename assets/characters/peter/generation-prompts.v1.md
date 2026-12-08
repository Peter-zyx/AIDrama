# Peter 生成提示词 · v1

## 六张肤质清理 · skin-clean-v1 · 内置 imagegen

对当前三张近景和三张全身图分别执行，同用以下完整提示词，输入与输出映射见 generated-references.v1.md：

Retouch this exact portrait, editing only the skin of the face and visible neck. Remove ALL distracting dark spots, acne-like marks, scattered brown speckles, patchy discoloration and unnatural mottled/shadow blotches, especially cheeks, temples, forehead, around the mouth and chin. Create a clean naturally even complexion, subtle realistic fine skin texture without conspicuous pores or speckles. Correct the blotches without turning skin white, waxy, plastic or heavily airbrushed. Preserve the EXACT identity and facial geometry, eye shape, alert gaze, eyebrow and hair details, lips, expression, facial volume and normal soft anatomical shading. Do not add freckles, moles or blemishes. Preserve original skin tone. Keep body proportions, clothing including fabric texture, pose, background, lighting, framing and image dimensions unchanged. No beauty reshaping, no makeup, no image-wide texture enhancement. Same image with clean facial skin only. Single image no text.


## 日常裤装 v3 · 内置 imagegen

共用提示词：

Precise wardrobe edit of the provided full-body portrait. Change ONLY the trousers as described below, keeping the EXACT same man, recognizable face, naturally alert eyes, hairstyle, upper garment, body pose, hands, seven-head-tall body proportions, shoe design, camera framing, light grey background and lighting. Maintain complete head-to-toe visibility. This man wears wide-leg athletic pants or sweatpants in everyday outfits. Make the trouser legs visibly roomy and wide from the thighs through the calves to an OPEN straight wide hem, with relaxed athletic drape and natural fabric folds, neither slim nor tapered, NO elastic ankle cuffs, no dress-trouser crease, no jeans, no giant balloon shape. Leg length remains unchanged, hem lightly rests on sneaker tops without hiding the entire shoes. Photorealistic single person, no text or collage. 

Campus v3：Replace charcoal suit trousers with dark charcoal wide-leg matte technical-jersey TRACK PANTS, soft athletic fabric, relaxed hips and generous leg room, subtle side seam, no stripes, no logos, no cargo pockets. Elastic waistband under cardigan. Keep the navy cardigan, light blue shirt and white sneakers exactly.

Date v3：Replace blue jeans with heather-grey wide-leg cotton-fleece SWEATPANTS, visibly soft sweatshirt fabric, natural substantial drape, relaxed roomy legs, open hems with slight break on shoes, elastic waist mostly concealed by sweater, no logos. Keep the oatmeal sweater and off-white sneakers exactly.


## 全身比例 v2：七头身修订

内置 imagegen；每张输入对应全身 v1 和真人 REF-01。共用提示词：

Edit image 1, a full-body wardrobe portrait, to correct the body proportions to a believable SEVEN-HEAD-TALL young male Korean-drama leading-man silhouette. Image 2 is the real-person facial identity anchor, preserve that same individual's face and original eye shape with naturally alert eyes. CRITICAL ANATOMICAL TARGET: total standing height from anatomical crown of head to soles is approximately 7 times the crown-to-chin head length (hair volume is not an extra head unit). Place the chin at about 1/7 of standing height below crown; crotch around the halfway point of standing height; keep natural torso length, modestly defined natural shoulder width about 2.3 head widths, believable arms, hands near upper-to-mid thigh, knees and feet anatomically placed. Achieve an attractive balanced youthful male lead silhouette with straight posture, gently defined waist, flattering trouser rise and clean leg line. Do not make the body squat, oversized head, stretched tiny head, excessively long legs, bulky body, or exaggerated fashion illustration anatomy. Reconstruct the clothed anatomy coherently, not a simple vertical stretch. Preserve the EXACT recognizable face, dark voluminous hair, natural skin, alert gentle gaze, outfit design/colors, plain pale-grey studio background and soft light from image 1. Keep calm youthful male university-student impression, no new makeup or face sculpting. Single photorealistic full-length person with full hair and both shoes visible, clear space above and below, camera level without perspective distortion, arms naturally relaxed with visible hands, no text, no measurements drawn, no collage.

PETER-GEN-04.v2 追加：Wardrobe remains navy cardigan, light blue shirt, charcoal straight trousers, white sneakers. Improve the cardigan fit so it ends at high hip rather than hanging like a long box; trousers sit at a natural slightly elevated waist. Seven-head proportion takes priority over matching original body geometry.

PETER-GEN-05.v2 追加：Wardrobe remains grey blazer, white crewneck T-shirt, charcoal straight trousers and black low-top shoes. Fit blazer cleanly around natural shoulders and lightly shaped waist, no exaggerated pads. Seven-head proportion takes priority over matching original body geometry.

PETER-GEN-06.v2 追加：Wardrobe remains oatmeal crewneck knit sweater, dark indigo straight-leg jeans and off-white low-top sneakers. Fit sweater neatly with hem ending at high hip, not a long bulky torso. Balanced seven-head-tall figure with natural straight legs. Seven-head proportion takes priority over matching original body geometry.



## 全身照批次 · 内置 imagegen · 2026-10-02

共用身份、构图与约束：

Create a single photorealistic FULL BODY wardrobe reference of the SAME real young man in the supplied photographs. Input 1 is the revised campus portrait: use its naturally alert, attentive gaze without droopy upper eyelids. Input 2 is the ORIGINAL real-person primary identity anchor: preserve his recognizable face, original facial proportions, full natural eyebrows, eye shape and spacing, rounded nose tip and nose width, full lips, softly tapering jaw and chin width. Do not replace with generic Korean actor features. Keep dense black hair with airy subtle curved fringe. Clean restrained Korean-inspired university-student styling, calm gentle expression, natural skin texture. Slight grooming only. Do not enlarge eyes, sharpen jaw, slim face, add makeup, whiten skin or exaggerate muscularity. Full-body shape is a plausible wardrobe visualization, not a measurement: use natural balanced average build without idealized model proportions or an excessively tall/slender body. Neutral relaxed standing posture, realistic head-to-body proportions, normal legs, no wide-angle distortion. Portrait orientation, entire person visible from top of hair to soles of shoes with generous space above and below, both hands and all shoes within frame, camera far enough away to show the whole person, no cropping. Light grey plain seamless studio background, soft flattering neutral daylight, grounded subtle foot shadow. One person only, no text, no collage, no props, no watermark. 

### PETER-GEN-04.v1

Outfit W01 CAMPUS: mist-blue cotton shirt with top button open, navy fine-knit button cardigan, charcoal straight-leg trousers and simple clean white low-top sneakers without visible logos. Arms hang comfortably at sides, relaxed fingers, shoulders facing camera. Show complete outfit head to toe, keep face detailed and identifiable.

### PETER-GEN-05.v1

Outfit W02 CLEAN COMMUTE: medium-grey lightweight softly structured single-breasted blazer, plain white crewneck cotton T-shirt, charcoal straight-leg trousers, simple dark low-top leather shoes without logos. Natural shoulder width, no heavy shoulder pads. Stand with a subtle weight shift and torso turned slightly, face looking to camera; both hands visible relaxed at sides. Entire body and shoes visible.

### PETER-GEN-06.v1

Outfit W03 EVERYDAY DATE: oatmeal fine-knit crewneck sweater, dark indigo straight-leg jeans with clean finish and no distressing, simple off-white low-top sneakers, no jewelry or jacket. Relaxed standing slight three-quarter torso pose, face looking to camera with very subtle closed-mouth warmth, both arms naturally at sides with visible hands. Full head-to-toe framing.


使用内置 imagegen，2026-10-02。每张均直接引用 PETER-REF-01.v1 与 PETER-REF-02.v1 原照，不以生成图递推身份。

## PETER-GEN-01 · v1

Use case: identity-preserve. Create one photorealistic portrait for a real-person character reference, single person, single frame, no collage or text. Image 1 (front grey suit black shirt) is the PRIMARY identity reference; image 2 only supplements youthful campus feeling, not skin color or facial geometry. Depict exactly this same person, not a generic actor. Preserve the primary photo's eye shape and spacing, full dark eyebrows, natural nose and nose width, full lips, oval face and naturally tapering but not pointed chin, cheek volume and slight asymmetry. Keep dense black hair with natural volume and lightly curved loose fringe. Young male university-student appearance, calm gentle restrained expression. Slightly more polished through hair grooming, flattering soft light and well-fitting simple Korean-inspired clothes only. Real skin detail, no excessive retouching, no whitening, no makeup look, no enlarged eyes, no sharpened V jaw, no exaggerated high nose, no mature or feminized styling. Identity fidelity is more important than beauty optimization.  Variant 1: neutral main identity portrait. Front-facing head and upper chest, eye-level portrait lens, complete hair and both shoulders, simple light grey studio background, grey tailored blazer and black collared shirt as in primary photo. Subtly groom the existing hairstyle, soft even daylight, sharp face, natural expression. Square image. Do not change facial features.

## PETER-GEN-02 · v1

Use case: identity-preserve. Create one photorealistic portrait for a real-person character reference, single person, single frame, no collage or text. Image 1 (front grey suit black shirt) is the PRIMARY identity reference; image 2 only supplements youthful campus feeling, not skin color or facial geometry. Depict exactly this same person, not a generic actor. Preserve the primary photo's eye shape and spacing, full dark eyebrows, natural nose and nose width, full lips, oval face and naturally tapering but not pointed chin, cheek volume and slight asymmetry. Keep dense black hair with natural volume and lightly curved loose fringe. Young male university-student appearance, calm gentle restrained expression. Slightly more polished through hair grooming, flattering soft light and well-fitting simple Korean-inspired clothes only. Real skin detail, no excessive retouching, no whitening, no makeup look, no enlarged eyes, no sharpened V jaw, no exaggerated high nose, no mature or feminized styling. Identity fidelity is more important than beauty optimization.  Variant 2: clean Korean-inspired campus wardrobe. Vertical waist-up portrait, front-facing with relaxed shoulders, looking naturally at camera. Mist-blue cotton shirt with top button open under a navy fine-knit cardigan, simple well-fitting silhouette, no tie, no crest, no logos, arms resting naturally. Pale cool grey plain studio backdrop, soft window-like daylight. The face is large and clear enough for identity comparison; entire hair visible. Preserve primary photo face faithfully; change clothing and framing, not identity.

## PETER-GEN-03 · v1

Use case: identity-preserve. Create one photorealistic portrait for a real-person character reference, single person, single frame, no collage or text. Image 1 (front grey suit black shirt) is the PRIMARY identity reference; image 2 only supplements youthful campus feeling, not skin color or facial geometry. Depict exactly this same person, not a generic actor. Preserve the primary photo's eye shape and spacing, full dark eyebrows, natural nose and nose width, full lips, oval face and naturally tapering but not pointed chin, cheek volume and slight asymmetry. Keep dense black hair with natural volume and lightly curved loose fringe. Young male university-student appearance, calm gentle restrained expression. Slightly more polished through hair grooming, flattering soft light and well-fitting simple Korean-inspired clothes only. Real skin detail, no excessive retouching, no whitening, no makeup look, no enlarged eyes, no sharpened V jaw, no exaggerated high nose, no mature or feminized styling. Identity fidelity is more important than beauty optimization.  Variant 3: understated everyday date outfit, oatmeal fine-knit crewneck sweater, no jewelry. Chest-up portrait with torso turned slightly about 25 degrees and face turned only slightly toward the camera, eyes looking into camera, very slight relaxed smile with closed lips. Preserve the primary photo's recognizable facial geometry and youthful look. Plain warm-grey studio backdrop, soft natural window light with neutral skin color, realistic textile texture. Complete hair and shoulders, portrait orientation. No dramatic cinematic grading, no scenery or props. This is a gentle wardrobe variation of the same real person.
