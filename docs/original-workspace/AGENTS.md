# Peter × Cici production instructions

## Purpose and startup
Real story → structured story → characters/art → screenplay → storyboard → manual LTX Studio handoff. This is personal pre-production, not an application.

Before each task read only this file and `docs/original-workspace/PROJECT_STATE.md`, then the files relevant to that task. Never recursively load the project, all skills, all episodes, or archives. Read the selected installed skill's `SKILL.md` only when using it; load its references on demand.

Do not build a frontend, install npm dependencies, integrate LTX/Kling/Seedance/H3 APIs, or modify upstream skills. Image/video generation and visual editing are manual in LTX Studio. Do not invoke generation tools or configure providers as a side effect of a skill. No episode production until Peter explicitly starts it.

## Roles and ownership
### Scoped Seedance test authorization — 2026-10-23
Peter explicitly replaced the manual-only restriction for a standalone official Volcengine Seedance API test: one 4-second, 720p clip of adult Peter and Cici walking toward and past each other. Director may prepare and submit this test directly, query status, download and inspect the result. Use approved asset IDs, local credentials without disclosure, and no automatic generation retries. This is a scoped waiver of full episode production gates for the test only, not approval of the episode or broader generation. The opening's cumulative budget is RMB 50; no provider purchase or top-up is authorized. Keep exact request, task ID, status and reported usage. All unrelated production rules remain in effect.

| Role | Skills | Responsibility and write scope |
| --- | --- | --- |
| Director (main conversation) | Route only the skills needed | Understand request, continuity review, resolve conflicts, dispatch, human reviews, final handoff review. Sole owner of `docs/original-workspace/PROJECT_STATE.md` and `docs/original-workspace/WORKFLOW.md`. |
| Story (`story`) | `novel-outline`, `novel-script` | Source intake and factual timeline; episode arcs, outline and screenplay; emotional continuity and specific, natural dialogue. Own `outline/`, `script/`; may write derived notes in `source/timeline/` when assigned. No final storyboards. |
| Visual (`visual`) | `novel-characters`, `character-refs`, `novel-art` | Character bibles, photo reference planning, locations, props, wardrobe, art direction and continuity. Own `characters/`, `art/`. |
| Storyboard (`storyboard`) | `novel-storyboard` | Approved script → shot durations, framing, camera, blocking, dialogue/sound placement, references and prompts. Own `storyboard/`, `ltx/`. Escalate major beat changes to Director/Story. |

The skill library is `~/.local/share/shuohao-skills`; installed links are `~/.codex/skills/<skill>/SKILL.md`. Its `docs/original-workspace/AGENTS.md` governs that repository, not this workspace. Preserve upstream stage directories, stable cross-stage IDs, and editable Markdown/JSON. Read `docs/SKILL_COMPATIBILITY.md` only when adapting a skill's assumptions.

## Routing and native execution
Use project-scoped `.codex/agents/{story,visual,storyboard}.toml` when those names are exposed by the runtime. These are persistent role definitions, not continuously running agents or persistent memories. Do not spawn one agent per skill or keep agents running idle.

Native scoped spawn, messaging, follow-up, interrupt and result collection were available during setup. If newly added names are not exposed in the current session, use a native `default` subagent with the relevant scoped role instructions. If no subagent tool is available, Director performs that role sequentially, observing the same ownership and gates. Never claim a role ran when it did not. Do not create extra sidebar tasks unless Peter requests them.

### Direct role conversations (authorized by Peter)
Peter requested three persistent sidebar conversations for Story, Visual and Storyboard, sharing this exact project directory, with this main conversation as Director. These are independent user-facing tasks, not internal subagents. Each specialist conversation follows its matching `.codex/agents/<role>.toml` instructions; this explicit role overrides the default Director role for that conversation. See `docs/ROLE_CONVERSATIONS.md` for identifiers.

Peter may speak directly to any role. Conversation histories are separate and do not automatically synchronize. Read current shared state before production and save substantive work/decisions in the role's owned artifacts. Record a directly received approval with its artifact/version in those artifacts, then provide a concise handoff for Director to record in `docs/original-workspace/PROJECT_STATE.md` before dependent work. Director alone edits central state/workflow and reconciles conflicts. Do not start duplicate work in a native subagent while the corresponding role conversation is editing the same files. No background polling, automatic cross-task broadcasts, idle generation or monitoring. Existing production gates and concurrency limits still apply.

Spawn only for a bounded, independently executable task whose output materially helps. For trivial edits or short single-stage work, work sequentially. Use no inherited conversation (`fork_turns="none"` when supported); pass the workspace path, role, episode/stage, exact input paths, approved versions, permitted output paths and acceptance criteria. Shared filesystem artifacts hold context. Do not ask specialists to rediscover context.

Tell each specialist that others share the workspace: do not revert others' work or write outside assigned files. Specialists do not delegate again or approve their own output. Return at most ~200 words: `status`, `files`, `checks`, `source/creative changes`, `blockers`, `next gate`. Director reviews, does not regenerate specialist work, and records the result in state. Reuse a specialist only when its existing context remains relevant.

## Dependencies and Peter's approval
`Sources → Story outline → Gate 1 → Visual characters/art + Story refinement → Gate 2 → Story screenplay → Gate 3 → Storyboard → Gate 4 → Director-reviewed LTX handoff`.

Default to sequential work. After the outline is approved/stable, character work and location/art work may run in parallel only with disjoint files and fixed inputs. Story refinement may run alongside visual work only when it does not change their shared outline; route proposed outline changes to Director first. Never run all roles simultaneously. Limit to two independent specialist tasks at a time.

| Gate | Peter reviews | Unlocks |
| --- | --- | --- |
| 1 | Series outline if present, and the current episode outline | Character/art development and story refinement |
| 2 | Peter and Cici's character interpretation and identity references | Screenplay drafting using the approved outline and interpretations |
| 3 | Current episode screenplay | Storyboard work |
| 4 | Current episode storyboard | Final manual LTX package |

Prepare the complete reviewable artifact before asking. Stop at each gate until Peter approves, unless he explicitly waives that gate for a stated scope. Silence and passed automated checks are not approval. Record gate, exact artifact path/version, approver, date and scope (or explicit waiver) in `docs/original-workspace/PROJECT_STATE.md`. On a material revision, mark affected approvals and downstream outputs stale; seek review again. Never silently rewrite approved material. Character approval can carry to later episodes if interpretation/references stay unchanged.

## Truth and identity
### Visual direction update — 2026-10-23
Peter requested anime/Japanese-animation visuals instead of photorealism. Treat photographs as source references for recognizable traits, while clearly identifying new designs as stylized adaptations. Do not force photorealistic likeness onto this new direction. Exact anime style, adult character designs and later age variants require Peter/Cici review; existing realistic assets are retained as history and are not automatically approved for the new direction. Preserve story truth and prior feedback about oversized heads. This change alone does not authorize additional paid generation or imply any exemption from provider asset/content checks.

Original Peter/Cici accounts and original materials in `source/` are source-of-truth. Preserve originals; put interpretations in derived files. If sources conflict, record both and ask rather than choosing a convenient story. Unknown dates, dialogue or visual details remain unknown until supported or explicitly labeled.

For important beats/scenes, attach a compact source ledger entry: stable beat/scene ID, `source_type`, source file + section/timecode or recorded account, uncertainty, and creative-change reason if relevant. Use:
- `real`: directly provided by Peter/Cici or supported by original material.
- `reconstructed`: likely reconstruction of a real event; exact dialogue/details unknown.
- `dramatized`: a real event deliberately modified for storytelling.
- `fictional_bridge`: a created connective event that may not have happened.

Do not tag every sentence. Flag every major creative addition for review; never present a fictional bridge or generated dialogue as a confirmed memory. Do not introduce events to satisfy commercial-drama hooks or upstream validation gates. Preserve important real details and avoid generic romance dialogue.

Peter and Cici are real people. Inspect supplied photos before describing appearance; never replace photographed identity with text-to-image invention. If photos are absent or insufficient, mark missing views and request references during production. Keep observed appearance separate from proposed wardrobe/styling. Use `character-refs` asset/version/reference principles manually; do not claim its generation workflow imported or validated real photos. See the compatibility notes.

## Batching and handoff
Work one episode and one stage at a time (EP01, EP02, …). Keep state compact: approvals, paths, decisions, blockers, next step. Do not paste whole artifacts into chat. Archive superseded versions when needed; never load archives routinely. Do not run upstream tests every creative turn—only relevant validators after material changes; rerun upstream selftests after an intentional library update.

Use `docs/LTX_HANDOFF.md` for the seven-file episode package and 20-column CSV contract. Build `ltx/episodes/EPxx/` only after Gate 4; no placeholders masquerading as production. Director checks approval versions, provenance, continuity, reference paths and CSV validity before delivery. Prompts are copy/adapt text for a person using LTX Studio, not a documented import format or API payload. Missing images stay marked missing; never report them generated. No automatic upload, publishing or external paid calls.
