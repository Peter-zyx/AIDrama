# Peter / Cici 本地声音测试

2026-10-23：按 Peter 的请求尝试第一方案 Qwen3-TTS + MLX Audio。

已完成：隔离 Python 3.13 环境，mlx-audio 0.6.1 安装，0.6B Base bf16 模型下载及加载成功，参考音频编码器加载成功；clone.py 命令行入口检查通过。
首轮测试已完成：用户提供 Memaco House 2.m4a（11.41 秒），原件副本保存在 references/sample-01/original.m4a。未指定说话人身份，暂以 sample-01 命名。本地 Faster-Whisper small 转写内容与建议朗读文本一致；未进行人工听校。Qwen 克隆生成 outputs/sample-01-test-v01.wav，24 kHz，4.48 秒，推理约 11.06 秒。输出自动回转写与目标台词一致，峰值 0.710，未出现幅度削波。本人相似度与自然程度仍待 Peter 试听。加载时 transformers 发出模型类型警告，但加载与实际推理正常结束。

模型：mlx-community/Qwen3-TTS-12Hz-0.6B-Base-bf16
已下载快照：1eccf1cb2519b5a4e8a95b5f0544f3303568164f
缓存位置：~/.cache/huggingface/hub/
依赖锁定：requirements-lock.txt

## 录音与复用方式

提供一人一段 15–30 秒干净录音，正常音量和语气，无背景音乐、其他人声和明显混响。手机语音备忘录即可。首次从中选择约 8–15 秒连续语音，并保存准确逐字稿。原始文件保留，裁剪件另存。

建议朗读（测试素材，不属于剧情或真实事件）：
“今天的天气还不错，我想出去走一走。你准备好了就告诉我，我们不用着急。对了，回来的时候记得买点水果，家里的橙子好像快吃完了。”

新台词测试：“你到了吗？我已经在楼下了，慢慢来，不着急。”

在项目根目录运行：

```sh
characters/voice-lab/.venv/bin/python assets/audio/voice-lab/clone.py \
  --reference /absolute/path/reference.wav \
  --transcript /absolute/path/reference.txt \
  --text '你到了吗？我已经在楼下了，慢慢来，不着急。' \
  --output characters/voice-lab/outputs/peter-test-v01.wav
```

脚本从本地缓存加载，不上传录音；输出 WAV 与生成记录 JSON，拒绝覆盖已有 WAV。生成后需要试听检查本人相似度、发音、停顿、截断和杂音。先稳定成人声线，再单独探索年龄变化；不可将升调直接视为可信童声。

官方资料：https://github.com/Blaizzy/mlx-audio/tree/main/mlx_audio/tts/models/qwen3_tts

首轮转写使用 audio-transcriber 流程；faster-whisper 的文件解码与当前 PyAV 存在参数兼容问题，已用 soundfile 读取并重采样到 16 kHz 数组后成功转写。录音未上传云端。测试台词为独立技术测试，不作为真实故事来源。

## 第二轮对照
Peter 反馈首版音色、音高、语气节奏均有偏差，音偏高；首版不作为定稿。保持同一参考音频、逐字稿、台词和种子，换 1.7B Base bf16 模型生成 outputs/sample-01-test-v02-1.7b.wav。未额外移调或变速，4.48 秒；模型推理约 7.67 秒（不含加载）。实际音色改善与否待 Peter 试听。

## 节奏与感情探索
Peter 对 sample-01-test-v02-1.7b.wav 的评价为“差不多了”，要求加入节奏和感情。仅作为技术试听阶段反馈，不代表正式角色或剧情审批。
保持 1.7B Base 和同一参考录音，生成两段虚构测试台词：
- sample-01-gentle-paced-v01.wav：由 gentle-v01 原声通过 atempo=0.92 轻微放缓，保持音高；文本加入句号、省略号。
- sample-01-upbeat-v01.wav：使用轻快招呼措辞与感叹号，未做变速变调。
这些是节奏/措辞实验，未使用 Base 不支持的情绪指令。情感表达及音色一致性待用户试听，不能将标点或变速等同于已成功控制情绪。若需要明确的笑意、委屈或激动表演，应测试用户相应情绪参考录音或另选支持情绪控制的克隆方案。

Peter 更喜欢温柔第一版，要求再快点、更自然。新试听 sample-01-gentle-natural-v02.wav 从未变速的 gentle-v01 原声以 atempo=1.02 处理，比此前 0.92 版约快 11%，保持音高；不重新生成，避免音色和表达漂移。自然程度待试听。
