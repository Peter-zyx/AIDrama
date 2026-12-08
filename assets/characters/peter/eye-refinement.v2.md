# Peter 眼神修订 · v2

Peter 本轮反馈：生成图眼皮略耷拉，本人眼神更有神。此直接自述补充 C01 角色要求：清冷不等于困倦，保持自然眼形和清醒、专注的视线。

使用内置 imagegen 对三张 v1 做局部编辑，以各自 v1 为编辑目标、真人 PETER-REF-01.v1 为身份参考。目标仅为减轻上眼睑压眼感，不以放大眼睛、夸张双眼皮或抬眉实现有神。

三张结果已目视检查：眼部调整轻微，服装、背景与姿态整体延续；生成编辑仍有细微非眼部纹理变化，不能宣称像素级不变。v1 保留，v2 待 Peter 确认，不自动替换身份主锚，也不视为 Gate 2 整体批准。

输出：generated/Peter-main-front.v2.png、generated/Peter-campus.v2.png、generated/Peter-date.v2.png。对应 PETER-GEN-01/02/03 的 v2，父图为各自 v1 + PETER-REF-01.v1；本轮不影响其他角色或镜头。

## 本轮完整共用提示词

Precise localized portrait edit. Image 1 is the generated portrait to edit; image 2 is the original real-person identity reference. The subject says his upper eyelids look slightly droopy in the generated picture and his actual gaze is more alert and lively. Correct ONLY the eyelid opening and gaze in image 1: subtly raise the upper eyelids to reduce drooping/heaviness, make the eyes look naturally attentive and engaged with the camera, with restrained natural catchlights. Keep the exact eye size, eye spacing, eyelid crease type, canthi, iris color and iris size; no enlarged eyes, no bulging, no surprised stare, no exaggerated double eyelids, no lifting eyebrows. Preserve identity from the original reference. Keep all other image 1 features, lips, expression, facial outline, hair, skin texture, outfit, pose, background, framing and lighting unchanged. It should look like the same person slightly more awake, not a different or heavily retouched person. One image, no text, no collage.

## 文件校验

- Peter-main-front.v2.png SHA-256: fd617113e7a3d2c30f77f9d6553d403bf07d088c376522bbf045920eca4ec872
  parent v1 SHA-256: 53bd5c90a5c9c4b64459386c645b8b86b2b5c77a94daf959e8424e5f600a2cb3
- Peter-campus.v2.png SHA-256: 187df2724c3ee513a7430f4308094af1c2c0349636448d1a882546d58f93ff09
  parent v1 SHA-256: 2b1e3e080c1c4ce1e8e5b5e35fc9442de1d32498402e0a5224b1604fada0be5a
- Peter-date.v2.png SHA-256: 5cc44aa8d5f79b324e34a7a7a387baa2db6b506f8e396b475196939f72a97f07
  parent v1 SHA-256: c9c0c29ff6780da4365e8268a4c1f5c713233549e4f9f99898703e78a3b947c4
