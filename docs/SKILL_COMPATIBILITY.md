# Skill compatibility with this production

Applies to the unmodified shuohao-skills clone at `~/.local/share/shuohao-skills`, inspected at commit `ef4ac0c313c7eeb1f918db5f0f0eb319745900bc`. Project instructions and Peter's requests take precedence over incompatible skill defaults. No upstream source patch is required.

## Stages and editable data
| Role / skill | Use here | Adaptation |
| --- | --- | --- |
| Story / novel-outline | Structured arcs, beats, character and asset inventory | Source is real accounts, not a novel; preserve factual provenance. Do not invent twists to satisfy fiction-oriented quality gates. |
| Story / novel-script | Scene/beat flow, dialogue and duration estimates | Approved facts and character interpretations constrain the script. Estimated speech time is not measured performance time. |
| Visual / novel-characters | Character bible, identity and continuity | Photos and Peter/Cici's accounts anchor identity; appearance and voice remain unknown when unsupported. |
| Visual / character-refs | Reference selection, anchors, version/dependency tracking | Manual project register only; its CLI has no documented photo-import/adopt workflow. |
| Visual / novel-art | Locations, props, lighting, wardrobe and visual anchors | Produce plans and reference requirements; actual generation/editing remains manual in LTX. |
| Storyboard / novel-storyboard | Beat coverage, shot timing, framing and continuity | Use the manual-LTX Markdown/CSV contract; its provider-specific export/validation is not LTX compatibility. |

Keep stage outputs under `outline/`, `characters/`, `art/`, `script/`, `storyboard/`. When upstream deterministic tools are useful, use their native readable JSON schemas and rendered Markdown; do not duplicate every intermediate unnecessarily. Episode basenames such as `EP01-outline.json` and `EP01-script.json` allow batching. Shared cast/art may use `Peter-Cici-cast.json` and `Peter-Cici-art.json`. Nothing is populated at setup.

Read each selected skill's `references/schema.md` before authoring its JSON. Preserve upstream entity IDs (`C01` character, `S01` scene/location, `P01` prop, `B01` beat); script scene/beat references start at 1. No shared upstream `$schema` or schema-version identifier was found: do not invent one. Project episode IDs are `EP01`; if native storyboard data is ever used, map its `E01-01` segment IDs explicitly to project shot IDs. Do not silently rename referenced IDs.

Keep provenance in a companion Markdown ledger if the upstream schema does not accept the needed fields. Map it by stable IDs; distinguish schema validity from Peter's creative approval. Report any validator mismatch honestly, including quality gates unsuitable for a factual adaptation. Never add invented content solely to make a validator green.

## Real-photo reference workflow
`character-refs/SKILL.md` expects generated front-full-body anchors and generated derived views. Its asset schema records model, prompts, hashes, confirmations and PNG metadata; it instructs against hand-editing `views`. Do not construct fake generated records or claim supplied photographs passed this workflow. Do not run provider configuration, `new`, `gen`, or `restyle` as a workaround.

When production reaches this stage, Visual creates `assets/characters/peter/references.md` and `assets/characters/cici/references.md` only as needed. Each selected asset records:

- Reference ID, subject, original path and SHA-256, source/provenance and intended view/use.
- Observed identity facts, unknowns, proposed styling separately, and Peter's approval status.
- Version, parent/reference IDs and hashes, superseded version, affected shots and manual LTX asset name if assigned.

Preserve original photos in `source/photos/`. A crop or manual edit is a separately named derived file with its parent reference; never overwrite the original. Choose real photo anchors with Peter, request missing views rather than inventing them, and mark dependent references/shots stale when an anchor changes. This is a project-owned convention, not a new upstream CLI capability. Gate 2 approves the interpretation and selected identity references.

## Storyboard and LTX boundary
Upstream storyboard production assumes H3 `h3Prompt`, picture alignment/timestamps, specific camera vocabulary and dialogue conventions, plus Seedance-specific shot fields/export assembly. Its default shot and segment durations belong to that pipeline; they are not documented LTX limits.

Use its planning principles while delivering `docs/LTX_HANDOFF.md`. Do not fabricate H3 payloads or run H3/Seedance exports to claim LTX readiness. The manual-LTX checklist is separate from upstream storyboard validation, and passing upstream selftests proves tool behavior on its fixtures, not compatibility of a future episode. If native storyboard validation is relevant later, disclose protocol-specific failures; use `--no-log` for check-only runs when appropriate.

If optional upstream HTML reports are ever used, preserve their relative asset layout. Upstream storyboard segment folders and `manifest.json` belong beside its report; moving them under an extra directory breaks default references. No such exports are created for the current manual workflow. Regenerable reports and large manual video exports stay out of Git by default.
