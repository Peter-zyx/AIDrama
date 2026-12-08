# Peter × Cici · AI Drama

人物、场景和声音集中在 `assets/`，每集的大纲、剧本、分镜与视频集中在 `episodes/`。当前只有 EP01；开头属于第一集，保留在其 exports 中。最新预览不代表最终批准。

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
 docs/                 制作说明、来源路径映射和旧工作区说明
```

## 快速查看

- [第一集大纲](episodes/EP01/outline/第一集.md)
- [第一集剧本](episodes/EP01/script/第一集.docx)
- [第一集分镜](episodes/EP01/storyboard/第一集分镜.md)
- [MOD01 制作模块](episodes/EP01/storyboard/第一集制作模块/EP01-MOD01.md)
- [第一段最新候选 v04](episodes/EP01/exports/EP01-MOD01-composite-v04/EP01-MOD01-12s-合成预览-v04.mp4)
- [20秒开头候选](episodes/EP01/exports/OPENING-UNIVERSITY-v07-retry-v01/opening-20s-university-replaced.mp4)
- [当前状态](PROJECT_STATE.md)

## 下载与迁移

图片、音视频、压缩包和Word文档使用 Git LFS。安装 Git LFS 后克隆，再运行 `git lfs pull` 获得实际媒体；仅下载源码ZIP不保证包含LFS媒体。

每个导入文件的旧路径、新路径和校验值见 [迁移清单](docs/MIGRATION_MANIFEST.csv)。原工作区未改动；历史版本完整保留。场景/人物包里有少量为独立交接保留的重复参考。

`.env`、密钥、Git内部记录、虚拟环境和模型缓存未纳入。历史API响应的临时下载签名已移除，任务ID及已下载文件保留。历史文档内的操作示例可能仍有旧目录或本机依赖，迁移清单是查找依据；合成脚本使用同目录相邻导出版本，声音环境需按依赖清单重建。
