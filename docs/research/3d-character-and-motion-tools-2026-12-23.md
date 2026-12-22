# Picture to 3D character, and movement: free tools (researched 2026-12-23)
Trigger: reel https://www.instagram.com/reels/Dg-_O-mCUu8/ (a tool list, no acting shown). Licences read on the repos; Tested by us: see the end.

| Job | Pick | Licence | Needs | Note |
|---|---|---|---|---|
| Picture to 3D | Pixal3D (TencentARC) | MIT | 16 to 24 GB GPU | can use front + back views |
| Picture to 3D, second try | TRELLIS.2 (Microsoft) | MIT | 24 GB GPU | model card: raw meshes can have small holes |
| Picture to 3D, in the reel | Hunyuan3D 2.1 | Tencent: output not allowed in EU, UK, South Korea | 24 GB+ | problem for public videos; the older 2.0 is on the Mac, its licence was not checked |
| Skeleton | SkinTokens (follow-up to UniRig, same team) | MIT | runs on Mac or GPU | no mention of face controls; training set includes VRoid (anime) |
| Movement from text | Kimodo (NVIDIA) | code Apache-2.0, SOMA models NVIDIA Open Model | 17 GB, or under 3 GB with text on CPU | trained on 700 h of real motion capture |
| Movement from text, other | HY-Motion 1.0 | Tencent: same region ban | 24 GB+ | skip |
| Movement from video | GVHMR | own registration licence | - | not read, skip for now |
| Ready moves | Mixamo, Quaternius | free to use, do not share Mixamo files / CC0 | none | plain walks, runs |
| All in one | AssetFurnace (Bingeljell/image-to-3dlab) | Apache-2.0 | 32 GB Mac recommended, ours is 16 | Pixal3D + SkinTokens + 21 moves; run it on Modal instead; collects anonymous usage, can be turned off |

- None of these was found to give face expressions. Papers (StdGEN++, TOPOS) name weak faces and messy mesh structure as known gaps of generated models.
- Modal on 2026-12-23: $1.45 of the $30 free December credit used, resets monthly, no rollover. L40S $1.99/h, A10G $0.99/h, A100 40 GB $2.19/h.
- Proposed split (waiting for his yes): keep our lead's head and face controls; tools for his movement, side characters and props.

## Tested 2026-12-23 (`~/Desktop/blender-experiments/characters/06-lead-gen/REPORT.md`)
- TRELLIS.2 and current Pixal3D need Meta's gated DINOv3 weights (access by request, Sourabh's click); not run. Pixal3D's model page is tagged "EU disallowed" despite MIT: check first.
- TRELLIS v1 (MIT, open) ran: hair as real 3D locks, better than ours from the back and turning; face, eyes and hands worse than ours. 4 views beat 1. Head and body must be generated separately. About $2.30 of free credit.
