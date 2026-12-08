# Setup validation — 2026-10-02

Scope: environment and workflow only. No real story, invented events, appearances, episode scenes, generated media or paid API integration. All production directories are empty.

## Environment
| Check | Result |
| --- | --- |
| OS | macOS 26.6.2; Darwin 25.6.0 arm64 |
| Workspace | `/Users/zhouyuxuan/Documents/ChatGPT/Peter-Cici-Drama` |
| Existing content | Only `.git/` before setup; no existing project configuration overwritten |
| Git | 2.50.1 (Apple Git-155) |
| Node | v24.15.0; meets upstream ≥18 |
| Codex | Desktop task; CLI 0.153.4 at `/Applications/ChatGPT.app/Contents/Resources/codex` |
| Skills directory | Existing `~/.codex/skills/` preserved; six target names absent before install |
| Dependencies | No npm packages installed |

## Upstream installation
- Origin verified: `https://github.com/eternityspring/shuohao-skills.git`.
- Existing-clone search found no match in the inspected common locations; created persistent clone at `~/.local/share/shuohao-skills`.
- Installed commit: `ef4ac0c313c7eeb1f918db5f0f0eb319745900bc`.
- Read upstream `docs/original-workspace/README.md`, `docs/original-workspace/AGENTS.md` and installer before project configuration.
- Ran `./scripts/install.sh --codex` successfully; no manual copies or duplicated skills.
- Verified all six links resolve exactly to the corresponding clone directories and each `SKILL.md` is readable: `novel-outline`, `novel-characters`, `character-refs`, `novel-art`, `novel-script`, `novel-storyboard`.
- Upstream `git status --porcelain` remained empty after installation and tests. No patches.

## Upstream tests
All commands ran from the upstream clone and exited 0.

| Command | Passed assertions | Failed |
| --- | ---: | ---: |
| `node skills/novel-outline/scripts/selftest.mjs` | 249 | 0 |
| `node skills/novel-characters/scripts/selftest.mjs` | 337 | 0 |
| `node skills/character-refs/scripts/selftest.mjs` | 230 | 0 |
| `node skills/novel-art/scripts/selftest.mjs` | 151 | 0 |
| `node skills/novel-script/scripts/selftest.mjs` | 154 | 0 |
| `node skills/novel-storyboard/scripts/selftest.mjs` | 323 | 0 |
| `node scripts/report-selftest.mjs` | 92 | 0 |
| **Total** | **1,536** | **0** |

Tests use upstream fixtures, not Peter/Cici material. `character-refs` exercises adapters against loopback mock HTTP services and creates synthetic temporary PNG fixtures through a local command; it calls no real image model or external provider. Other suites test local deterministic logic. These results do not certify a future production artifact or LTX import compatibility.

## Native multi-agent status
- `codex features list`: `multi_agent` stable/enabled; `multi_agent_v2` disabled. No feature flags or global user settings changed.
- This task exposes native spawn, follow-up, messaging, interrupt, list and wait functions; seven total concurrent slots were available. Workspace policy limits useful specialist concurrency to two, usually one.
- One default native subagent successfully performed a bounded read-only upstream compatibility audit, without inherited conversation. Its concise result was received by Director. No production specialist was run on story content.
- Persistent project-scoped role definitions created in `docs/original-workspace/.codex/agents/story.toml`, `visual.toml`, `storyboard.toml`; all three parse as TOML with required `name`, `description`, `developer_instructions`. No model/effort overrides.
- Format follows [Codex custom-agent documentation](https://developers.openai.com/codex/subagents/), corroborated by an existing installed custom-agent file. These are role definitions, not background processes or durable memory.
- Current tool schema did not expose the new names. A fresh CLI `codex debug prompt-input` exited 0 but did not display their descriptions, so custom-name discovery/dispatch is **not verified**. It is not claimed to be tested. A fresh session may expose them; otherwise use the tested native-default scoped-role fallback. With no subagent tools, Director executes the same role sequentially.
- A diagnostic attempt with `--strict-config` was rejected because `codex debug` does not support that option; retried without it. This is not an upstream test failure.

## Workspace and workflow dry-run
- All 17 requested production directories exist, including both photo/character folders and the four LTX areas. No files were created merely to fill them.
- Project `docs/original-workspace/AGENTS.md`, compact `docs/original-workspace/PROJECT_STATE.md`, Mermaid `docs/original-workspace/WORKFLOW.md` and `docs/original-workspace/README.md` exist; upstream instructions were not copied over them.
- Director owns state/workflow; Story, Visual and Storyboard have scoped duties, skill mappings and file ownership. Shared-file and concise-result rules are explicit.
- Outline approval precedes visual development; character approval precedes screenplay; screenplay approval precedes storyboard; storyboard approval precedes LTX packaging. Material changes invalidate downstream approvals.
- Only independent work after a stable approved outline may overlap. No task requires simultaneous execution of all roles.
- Context is limited to instructions/state and task-relevant files; no full-project scanning, full-history forks or automatic whole-series generation.
- Truth labels and stable source references separate real, reconstructed, dramatized and fictional-bridge beats. Real-photo identity workflow and upstream limitations are documented.
- Manual LTX specification defines all seven episode files, every requested human storyboard field and the exact 20-column CSV header. No EP01 package exists yet.
- No custom frontend, server, npm manifest, image/video generation integration, LTX API adapter or paid provider credentials were added.
- The same scoped audit subagent reviewed the finished instructions, role files and handoff/compatibility documents: PASS, with no material contradictions found. No additional agents were spawned.

Setup is ready for source intake when Peter explicitly requests it. Creative gates remain unapproved.
