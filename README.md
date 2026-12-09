# Peter × Cici · AI Drama

《Peter × Cici》是一部三集校园短剧。人物、场景和声音素材在 `assets/`，各集的大纲、剧本和视频在 `episodes/`。下列链接可打开每集的 1080p、30 帧中文配音视频及配套 SRT 字幕。

| 集数 | 中文配音视频与字幕 |
| --- | --- |
| EP01 · 相遇的第一天 | [视频与字幕](episodes/EP01/exports/中文配音版/) |
| EP02 · 再走一趟 | [视频与字幕](episodes/EP02/exports/中文配音版/) |
| EP03 · 终于说出口 | [视频与字幕](episodes/EP03/exports/中文配音版/) |

## 三集中文配音版的制作流程

| 制作环节 | 模型或工具 | 在本片中的用途 |
| --- | --- | --- |
| 角色与镜头参考 | OpenAI ImageGen | 根据角色的五官、身形和当集服装制作定装图与镜头参考图。选定的参考图作为图生视频的首帧，帮助同一角色在切换机位后保持一致。 |
| 本地视频生成 | ComfyUI + LTX-2.5 | 在 Windows 本机运行 ComfyUI，用节点连接首帧、动作提示词、采样、放大和解码。视频模型使用 LTX-2.5 的 22B 蒸馏版（NVFP4 量化）。 |
| 提示词编码与画面放大 | Gemma 4 12B 文本编码器（INT8）、LTX-2.5 潜空间 2× 放大模型 | 文本编码器处理表演和镜头指令。工作流先生成低分辨率画面，再在潜空间放大、细化，最后通过 LTX 视频 VAE 解码。 |
| 角色音色设计 | Qwen3-TTS-12Hz-1.7B-VoiceDesign | 根据普通话发音、年龄感和说话方式生成试听样本，分别选定 Peter 和 Cici 的参考音色。 |
| 普通话对白与内心独白 | Qwen3-TTS-12Hz-1.7B-Base | 在本机用角色的参考音频及其文本逐句合成，再按停顿、情绪和镜头时长对齐。三集沿用同一对音色，微信文字消息保留为屏幕文字。 |
| 剪辑与校对 | Python、FFmpeg、SenseVoice（sherpa-onnx） | 调整镜头节奏，混合对白与环境声，用中文语音识别辅助核对台词，再导出视频和字幕。 |

例如第二集开场，首帧确定了 Peter 的白色粗织毛衣、Cici 的黑色大衣与灰围巾，以及两人在宿舍门前的位置。提示词指定两人从远处走近、机位留在门口。按镜头制作后，可以单独调整这段走位，保留已经选定的结尾。

## 仓库结构

```text
assets/
├── characters/        人物参考、各年龄设定、原始设定集
├── scenes/            宿舍等场景与道具参考
├── audio/voice-lab/   原始录音、声音测试、脚本及依赖清单
└── reference-packs/   Imperial场景、人物与实际提交素材包
episodes/EP01/
├── outline/           第一集大纲
├── script/            第一集剧本（Word / JSON）
├── storyboard/        主分镜、模块、制作计划、提示词与参考绑定
└── exports/           开头、A/B原片、后期v01–v04及可编辑素材
experiments/           独立走路测试
docs/                  制作说明、来源路径映射和旧工作区说明
```

## 第一集早期制作资料

- [第一集大纲](episodes/EP01/outline/第一集.md)
- [第一集剧本](episodes/EP01/script/第一集.docx)
- [第一集分镜](episodes/EP01/storyboard/第一集分镜.md)
- [MOD01 制作模块](episodes/EP01/storyboard/第一集制作模块/EP01-MOD01.md)
- [第一段候选 v04](episodes/EP01/exports/EP01-MOD01-composite-v04/EP01-MOD01-12s-合成预览-v04.mp4)
- [20秒开头候选](episodes/EP01/exports/OPENING-UNIVERSITY-v07-retry-v01/opening-20s-university-replaced.mp4)
- [EP01-MOD01 阶段记录](PROJECT_STATE.md)

## 下载与迁移

图片、音视频、压缩包和Word文档使用 Git LFS。安装 Git LFS 后克隆，再运行 `git lfs pull` 获得实际媒体；仅下载源码ZIP不保证包含LFS媒体。

每个导入文件的旧路径、新路径和校验值见 [迁移清单](docs/MIGRATION_MANIFEST.csv)。原工作区未改动；历史版本完整保留。场景/人物包里有少量为独立交接保留的重复参考。

`.env`、密钥、Git内部记录、虚拟环境和模型缓存未纳入。历史API响应的临时下载签名已移除，任务ID及已下载文件保留。历史文档内的操作示例可能仍有旧目录或本机依赖，迁移清单是查找依据；合成脚本使用同目录相邻导出版本，声音环境需按依赖清单重建。
