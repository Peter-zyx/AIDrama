# 角色对话入口

Peter 于 2026-10-02 授权建立固定角色对话，全部直接使用同一个项目目录：`/Users/zhouyuxuan/Documents/ChatGPT/Peter-Cici-Drama`。没有另建 worktree。

| 入口 | 负责什么 | Task ID |
| --- | --- | --- |
| 🎬 Director｜导演 | 总体方向、协调、中央状态和审批记录 | `01a0fe60-9e7f-7402-b1a9-d87d2d75e641` |
| ✍️ Story｜编剧 | 真实故事、时间线、大纲、剧本 | `01a0fe6d-eeca-7ce1-9798-785a2dbffc7b` |
| 🎨 Visual｜美术 | 真人照片参考、人物、服装、场景和道具 | `01a0fe6e-3f8f-7032-809b-8ec815e739a7` |
| 🎞️ Storyboard｜分镜 | 镜头、节奏、提示词和 LTX 手工交付 | `01a0fe6e-d049-74e0-9492-36f211837b9e` |

从 Codex 侧边栏的「🎬 Peter × Cici 剧组」分组中打开对应任务即可直接聊天，顺序为导演、编剧、美术、分镜。四个任务仍属于 Peter-Cici-Drama 项目。以上是独立对话入口，不是单独的 macOS 应用窗口，也不是内部 subagent 的实时镜像。

各入口共享文件，但聊天记录不会自动同步。正式成果和重要决定保存到各角色负责的文件中；审批注明对应版本，由 Director 汇总到 docs/original-workspace/PROJECT_STATE.md 后再推进依赖阶段。原有四道审批门不变。

默认由 Peter 选择对话入口。Director 需要协调时可按这里的任务 ID 定向交接，并说明输入、写入范围和完成条件；不自动广播全部聊天、不后台轮询、不同时派另一个 subagent 修改相同文件。角色入口空闲时不持续工作。本次只初始化入口，不启动 EP01。
