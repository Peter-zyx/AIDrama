# Manual LTX handoff contract

Create an episode package only after Peter approves the screenplay (Gate 3) and storyboard (Gate 4), with prerequisite outline/character approvals still valid. This is a human-readable copy/adapt package, not an LTX API payload or a guaranteed CSV import format.

```text
ltx/episodes/EP01/
├── docs/original-workspace/README.md
├── story-summary.md
├── characters.md
├── locations.md
├── screenplay.md
├── storyboard.md
└── shots.csv
```

| File | Required content |
| --- | --- |
| docs/original-workspace/README.md | Episode/package version, approval records, exact source versions, files and manual LTX steps, unresolved issues and missing assets. |
| story-summary.md | Approved episode arc, important scene provenance and explicit creative additions. |
| characters.md | Characters used, approved identity/reference versions, wardrobe/voice notes and unknowns; links to shared approved assets. |
| locations.md | Locations used, approved visual anchors, props, time/light states, missing references. |
| screenplay.md | Snapshot of the approved screenplay; retain source path/version and provenance links. |
| storyboard.md | Human-readable approved shot list, scene purposes, continuity and references. |
| shots.csv | Same approved shots as storyboard, using the contract below. |

Package copies are snapshots, not competing originals. Director records exact source versions or hashes in README; if those sources materially change, mark the package stale and rebuild only after reapproval. Keep original source truth in `source/`. Use paths relative to the episode package for linked files, and verify each one. Document assets that must be selected/uploaded manually; never claim uploading has happened.

## CSV
Use this exact header order (20 columns):

```csv
episode,scene,shot_id,duration_seconds,characters,location,time_of_day,action,emotion,shot_size,camera_angle,camera_movement,blocking,dialogue,sound,reference_images,image_prompt,video_prompt,continuity_notes,status
```

UTF-8, comma delimiter; quote fields containing commas, quotes or newlines, and double embedded quotes. Use a standard CSV writer/parser, not string concatenation. One row per shot; `duration_seconds` is a positive number. IDs are unique and stable, for example the naming pattern `EPxx-SCxx-SHxxx`; a naming pattern is not episode content. Preserve script scene IDs or record an explicit mapping.

Use semicolons inside `characters` and `reference_images` for lists of stable IDs/paths; dialogue retains speaker names and order. Distinguish speech, ambience, effects and music proposals in `sound`. Put lighting/state/wardrobe continuity, source beat IDs and any important dramatization marker in `continuity_notes`, linked to the provenance ledger. Blank dialogue means no spoken dialogue; unknown information must be labeled, not silently guessed.

Status vocabulary: `draft`, `needs_review`, `approved`, `blocked_missing_reference`, `stale`, `handed_off`. Creative approval and asset readiness are distinct: a Gate-4-approved storyboard can still have missing reference assets. Mark those shots blocked and list them prominently in README. `handed_off` means delivered for manual use, never generated/rendered.

## Human storyboard fields
Each shot contains: **Shot ID, Duration, Purpose, Character(s), Location, Action, Emotion, Camera, Dialogue, References, Image Prompt, Video Prompt, Continuity Notes**. Camera covers size, angle, movement and blocking. Include sound and source scene/beat IDs alongside those fields.

Image prompts specify a still composition using approved identity/location/wardrobe anchors. Video prompts describe timed action, emotion, blocking and camera movement from those references. Keep spoken dialogue explicit and avoid conflicting instructions. Reference requirements may be written while the files are missing, but must be marked missing. Prompt wording is ready for a human to adapt in LTX Studio; make no undocumented platform-limit or perfect-compatibility claims.

## Director's release check
1. Confirm all relevant gates and exact versions; no stale upstream material.
2. Compare storyboard/CSV shot IDs, order, dialogue and durations; total timing must match the approved plan, with estimates labeled.
3. Check scene/beat coverage, character/wardrobe/location continuity and all major creative additions.
4. Parse CSV, verify the 20-column header, unique IDs, positive durations and reference paths. Report missing files rather than fabricating them.
5. Include all seven files and a concise manual instruction: set up characters/locations in LTX, select approved references, paste/adapt screenplay and shot prompts, then generate/edit manually.

No actual EP01 directory or shot rows are created during environment setup.
