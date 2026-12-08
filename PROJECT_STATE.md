# Project State

## Current Episode
EP01 — MOD01 only

## Current Stage
2026-10-27 repair: removed rectangular donor-tile boundary; tightened hand alpha; background fabric remains softer in repaired area. Motion, UI, sound and 0.7s lock hold unchanged.
EP01-MOD01 composite v04 matte-repair test ready for Peter review. Existing right-hand cutout animated toward UI controls; lock screen shortened to ~0.7s stable hold. No Seedance or other generation. File: storyboard/exports/EP01-MOD01-composite-v04/EP01-MOD01-12s-合成预览-v04.mp4.

## Approved
- 2026-10-27: Peter authorized a post-production right-hand motion test and shorter lock-screen display. No new video generation. This overrides the earlier minimum 2-second date hold for this trial.
- 2026-10-27: Peter accepted MOD01 A/B candidates and requested UI/date/sound compositing, explicitly no video regeneration. Approval covers these source clips only; composite awaits review.
- Peter now explicitly authorized MOD01 A and B using latest references and storyboard: 6 seconds each, no extra handles, A checked before B, no automatic reroll or later modules.
- 2026-10-26: Peter authorized one university-only 11-second reroll and clarified budget: each generation may cost up to RMB 50 (replaces prior cumulative RMB 50 cap). Preserve first 9 seconds. Normalize entrance EXIF orientation before submission.
- 2026-10-26: Peter explicitly requested generating `episodes/EP01/storyboard/Peter-Cici-开头分镜-搭档交接版-v07-20秒.md` with supplied new characters and authorized reconstructed childhood animation. Scoped 20-second 720p test authorization overrides prior pause and full-production gates for this test; latest character wardrobe overrides outdated suggestions. No automatic reroll; cumulative RMB 50 budget retained.
- 2026-10-25: Peter selected the university Peter/Cici sheets from `/Users/zhouyuxuan/Downloads/人物.zip` for one additional 4-second 720p walk-past test, same action as v01. Scoped test approval only, not blanket character or episode approval; one submission, no automatic retry.
- 2026-10-23: switch from photorealistic visuals to anime/Japanese-animation direction. This approves the direction only, not new character designs, platform eligibility or another paid generation.
- Formal episode Gates 1–4 pending reconciliation; no blanket episode approval.
- 2026-10-23 Peter authorized one standalone 4-second 720p Seedance test: adult Peter and Cici approach and pass each other. Scoped test gate waiver only; default 16:9, silent, no auto-retry.

## In Progress
- MOD01 A `cgt-20261028044640-aso8m` and B `cgt-20261028045058-y1bot` succeeded. Total 261000 tokens, estimated RMB 18.27; actual bill unverified. Each raw MP4 is 1280×720/24fps/6.041667s; provider duration and usage are 6s each. Direct joined review base is 12s. No extra handles or reroll.
- A wake/sit/phone actions broadly present, but phone hold starts late. B stable phone with prolonged finger occlusion; needs UI mask. A/B phone height changes at cut. Peter accepted both source candidates; composite review pending.
- Earlier opening and reference histories remain in their exports/art records; this approval covers MOD01 only.

## Blocked
- None for this preview. Exact WeChat target-version pixel parity remains unverified without native reference screenshots. B now uses a held plate and an animated hand cutout. Stretching and cloth patch artifacts remain possible; this is a post-production test, pending Peter review.

## Next
- Peter reviews MOD01 composite v04 matte/background repair. No automatic reroll or later modules.

## Important Decisions
- MOD01 latest instruction: A duration=6s, B duration=6s, total generated=12s, no extra paid handles. Approx RMB 18.2 based on prior usage; Peter has now explicitly authorized generation.
- Original workflow used manual LTX. Peter now authorized Director's official Volcengine API test; budget clarified by Peter on 2026-10-26 as maximum RMB 50 per generation, no top-up.
- shuohao-skills supplies SOPs; upstream remains unmodified.
- Director + Story + Visual + Storyboard; scoped work only.
- Peter authorized separate role conversations sharing this project directory; histories remain separate. Routing IDs are in `docs/ROLE_CONVERSATIONS.md`.
- Four explicit human review gates; no automatic stage advancement.
- Real story/provenance remain unchanged. Photos inform recognizable traits, but the new visual target is explicitly stylized anime, not a photorealistic face replica. Existing photorealistic assets remain as history, not approved anime references. Style change does not imply exemption from provider review.

## Open Questions
- During intake: story material, intended audience/privacy boundaries, tone, language, episode length and photo selection.

## Setup Evidence
- See `docs/SETUP_VALIDATION.md` for environment, installation, tests and runtime limitations.

## Repository migration — 2026-12-08
- Current repository: Peter-zyx/AIDrama. Shared assets in assets/; episode material in episodes/EP01/; independent walk-past tests in experiments/.
- Imported 439 source files including original 人物.zip. Source workspace preserved. Per-file paths and hashes: docs/MIGRATION_MANIFEST.csv.
- Historical approval states remain unchanged. Latest MOD01 v04 is a review candidate, not a final approved episode.
