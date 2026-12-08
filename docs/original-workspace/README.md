# Peter × Cici AI Short Drama

A lightweight workspace for adapting Peter and Cici's real story into reviewed pre-production materials for manual use in LTX Studio. Setup is complete; EP01 has not begun.

Start with `docs/original-workspace/AGENTS.md` and `docs/original-workspace/PROJECT_STATE.md`. `docs/original-workspace/WORKFLOW.md` shows the stages and Peter's four approval gates.

```text
Director
├── Story Agent       novel-outline, novel-script
├── Visual Agent      novel-characters, character-refs, novel-art
└── Storyboard Agent  novel-storyboard
```

## Workspace
| Directory | Purpose |
| --- | --- |
| `source/story/`, `source/timeline/` | Original accounts and derived factual timeline |
| `source/photos/peter/`, `source/photos/cici/`, `source/references/` | Original identity photos and supporting references |
| `outline/`, `characters/peter/`, `characters/cici/`, `art/` | Outlines, character bibles, locations and props |
| `script/`, `storyboard/` | Episode screenplays and shot plans |
| `ltx/characters/`, `ltx/locations/` | Approved shared reference manifests when needed |
| `ltx/episodes/`, `ltx/exports/` | Reviewed episode handoffs and later manual exports |
| `archive/` | Superseded artifacts, retained when useful |

Empty production directories are intentional. Git does not track empty directories; recreate them from this table when moving the workspace. No sample story or EP01 package has been generated.

## Installed library
Persistent clone: `~/.local/share/shuohao-skills`, from [eternityspring/shuohao-skills](https://github.com/eternityspring/shuohao-skills). Installed with its own `./scripts/install.sh --codex`; all six skill links live in `~/.codex/skills/`. No npm install or upstream patch.

To update intentionally: inspect the clone's origin and clean working tree first, then run `git pull --ff-only` and the selftests documented in `docs/SETUP_VALIDATION.md`. Links immediately reflect upstream changes; record the new commit and test results. Do not update the library automatically during creative work.

## Runtime
Native scoped subagents are available and were exercised in a read-only setup audit. Project role definitions are in `.codex/agents/`. They use the documented [Codex custom-agent format](https://developers.openai.com/codex/subagents/). Model and reasoning settings inherit your defaults.

Installed skills are available on the next turn. Newly defined agent names may require a fresh session; consult setup validation for what was actually discovered. If a name is unavailable, Director passes its instructions to a native default subagent. If subagents are unavailable entirely, Director follows the roles sequentially. These definitions do not run background workers or provide persistent agent memory.

## Example prompts
Peter also has dedicated Story, Visual and Storyboard conversations in the sidebar, using the same project directory. See `docs/ROLE_CONVERSATIONS.md` for the role directory. They share saved files, not live conversation history; approvals and key decisions must reach the Director's central state before dependent work.

1. “Director, I want to start EP01. Help me ingest the real story first.”
2. “Ask Story Agent to turn this event into an episode outline without inventing new events.”
3. “Ask Visual Agent to prepare Peter and Cici's character references from the photos I provide.”
4. “Turn the approved EP01 screenplay into a storyboard.”
5. “Prepare the approved storyboard as an LTX handoff package.”

The Director checks prerequisites and asks for missing approvals before downstream work. Detailed delivery rules are in `docs/LTX_HANDOFF.md`; skill limitations are in `docs/SKILL_COMPATIBILITY.md`.
