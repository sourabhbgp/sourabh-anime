# Anime-walk references: sources and licences (Job 1, 2026-11-10)

Rule: we copy motion and timing only, never another character's look.

| Item | In this folder | Use |
|---|---|---|
| 100STYLE `Proud_FW.bvh` | `100style_Proud_FW.bvh` (unmodified) | **Final render OK**, with a credit (below) |
| 100STYLE `Dataset_List.csv`, `Frame_Cuts.csv` | yes (unmodified) | Same licence; style text and clean frame ranges |
| Unity-chan model and walk | no (stays in `public/refwalk/unitychan/`, gitignored) | **Study only**: private compare page |
| TV anime clips (sakugabooru) | no (URLs only) | **Study only**: timing, never copied into a render |
| CMU 91_33, 91_23, 104_44 | no (`data/refmotion/`, gitignored) | Not picked. Licence would allow a render |

## 1. The motion pick: 100STYLE, Proud, forward walk

- Source: Ian Mason, Sebastian Starke, Taku Komura, "Real-Time Style Modelling of Human Locomotion via Feature-Wise
  Transformations and Local Motion Phases" (2022). Dataset page: https://www.ianxmason.com/100style/ .
  Files: https://zenodo.org/records/8127870 (`100STYLE.zip`, path `100STYLE/Proud/Proud_FW.bvh`).
- Checked: our file is byte for byte the file inside the Zenodo zip.
  sha256 `dde403f6e8a64f1ff13689354d6b3e495c41c295fe364c620965ba98beeb7dca` (4,608,339 bytes).
  The two CSV files were read out of the same zip.
- Licence: Creative Commons Attribution 4.0 International (CC BY 4.0). Zenodo record metadata says `cc-by-4.0`.
  The dataset page says (read 2026-11-10, section "Citation, Creditation & Licensing"):
  > For creative or commercial work please credit in an appropriate way. E.g. "The 100STYLE Dataset - Ian Mason".
  > This work is licensed under a Creative Commons Attribution 4.0 International License.
- Key clauses, https://creativecommons.org/licenses/by/4.0/legalcode :
  > Section 2(a)(1): Subject to the terms and conditions of this Public License, the Licensor hereby grants You a
  > worldwide, royalty-free, non-sublicensable, non-exclusive, irrevocable license to exercise the Licensed Rights in
  > the Licensed Material to: a. reproduce and Share the Licensed Material, in whole or in part; and b. produce,
  > reproduce, and Share Adapted Material.

  > Section 3(a)(1): If You Share the Licensed Material (including in modified form), You must: a. retain [...]
  > identification of the creator(s) of the Licensed Material [...]; b. indicate if You modified the Licensed Material
  > [...]; and c. indicate the Licensed Material is licensed under this Public License, and include the text of, or
  > the URI or hyperlink to, this Public License.

  CC BY 4.0 has no non-commercial term, so monetised reels and videos are allowed.
- **What it asks of us.** Any published video whose walk is built from this file carries a credit, in the caption or
  description. Suggested line: `Walk motion adapted from The 100STYLE Dataset, Ian Mason (CC BY 4.0)`.
  Keep this file next to the data. A baked table made from it (for example `walkAnime.json`) is adapted material:
  say so in the notes beside it.

## 2. The benchmark character: Unity-chan (study only)

- Files: `public/refwalk/unitychan/` (model, `unitychan_WALK00_F.fbx`, textures, the three licence PDFs), from
  github.com/hecomi/uLipSync. Owner: Unity Technologies Japan. Licence: Unity-Chan License Terms 2.00
  (https://unity-chan.com/contents/license_en/ ; full text read from `license/01_UCL2.0_Terms_EN.pdf`).
- What the terms say:
  > Article 3.1: [...] the Company non-exclusively permits to the Users the following acts [...] (1) Creation of
  > Derivative Works of the Company's Characters; (2) Performance, screening, public transmission, display or
  > distribution [...] by the Users themselves by using Derivative Works of the Company's Characters created by the User

  > Article 3.3: In the event the User performs the use permitted under Article 3.1, the User shall display either the
  > license logo or license sign separately specified next to the said Derivative Work [...]

  The preamble covers use "regardless of whether or not consideration is received", so the terms have no
  non-commercial bar. Article 3.2 bars political, religious, adult-for-profit and "looks official" uses.
- **Verdict.** Showing her on our private compare page is fine. Put the sign `© Unity Technologies Japan/UCL` on that
  page. Never commit her files to our repo without the licence files (Article 3.4).
- **Why still study only.** She is another character's look, which our rule excludes from any published render.
  Her walk data moved onto our hero is a separate question: Article 1.1(3) says data "converted to items other than
  the Company's Characters" falls under the Asset Store Terms of Use and EULA, which nobody here has read. So her
  walk is a benchmark to look at, never a motion source.

## 3. TV anime clips (timing study only, not stored)

Copyrighted footage. Watched as frames in a scratch folder and deleted; nothing from them is in this repo or in any
render. URLs and readings are in `../NOTES.md`, section "Job 1 result".

- https://www.sakugabooru.com/post/show/308866 (Yomi no Tsugai, episode 12)
- https://www.sakugabooru.com/post/show/313440 (JoJo's Bizarre Adventure: Vento Aureo, opening 2, Tetsuya Takeuchi)

## 4. Not picked

- CMU Graphics Lab Motion Capture Database (http://mocap.cs.cmu.edu/, read again 2026-11-10): "This dataset of motions
  is free for all uses." and "You may include this data in commercially-sold products, but you may not resell this
  data directly, even in converted form." A render would be allowed; the styled walks lost on looks (see the notes).
- Excluded earlier on licence: Bandai Namco (CC BY-NC), LAFAN1 (NC-ND), Mixamo (login).
