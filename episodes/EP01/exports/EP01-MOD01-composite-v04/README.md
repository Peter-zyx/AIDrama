# MOD01 v04 抠像与背景修补

针对Peter截图的方形接缝修复：上一版背景修补纹理只粘贴在矩形区域内，而羽化遮罩超出了区域，造成硬边。本版使用覆盖整个遮罩区域的连续纹理，按手部轮廓扩展后融合；手部遮罩取消膨胀以减少带入裤子边缘。

沿用v03全部动作关键帧、UI时序、0.7秒锁屏、音轨和12秒时长，不调用Seedance或其他生成API。原v03保留。

检查：三次点击关键帧的明显矩形边界已消除；抠像背景局部偏软，手部仿射变形仍存在。此版仍待Peter观感审核，不宣称无痕或最终完成。

编辑源：render.py、assets/right-hand-layer.png、assets/background-repair-mask.png、assets/clean-plate.png、hand-keyframes.json。
