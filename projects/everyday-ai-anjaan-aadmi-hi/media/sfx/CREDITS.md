# Sounds: reel nine "Anjaan aadmi"

Built by `make_sfx.py` (this folder); placed by `media/mix/mix.py`. No music. Nothing from ElevenLabs.

| Source id | Link | Author | Licence |
|---|---|---|---|
| C-page | https://commons.wikimedia.org/wiki/File:Turning_a_page.ogg | planish | Public domain |
| C-paper | https://commons.wikimedia.org/wiki/File:Book_paper_pages_assorted.ogg | stephan (pdsounds.org) | Public domain |
| Synth | ours (numpy, seeded) | | ours |

| File | Length s | From | Treatment, cue |
|---|---|---|---|
| paper-turn.wav | 0.25 | C-page 1.16 to 1.38 s | pitched down 2 st (bigger sheet), hp 150, lp 9 kHz, small-room reflections; 3.92 (after "Kaun hai?") |
| paper-lower.wav | 0.36 | C-page 1.70 to 2.00 s | same, 4 dB down, lp 5 kHz (softer); 12.27 (paper dips, comic pause) |
| paper-up.wav | 0.65 | C-paper 13.60 to 14.15 s | same chain; 15.22 (paper back up, shake) |
| paper-snap.wav | 0.32 | C-paper 4.26 to 4.52 s | same chain; 20.45 (the button) |
| room-bed.wav | 22.5 | Synth | daytime room air (70 to 1600 Hz noise, slow +-1.5 dB drift) plus a far traffic wash through a closed window (60 to 420 Hz) swelling for three passing vehicles; no tone, no loop; about 29 dB under speech |

Rejected: "Ambient classroom mono.ogg" (PD) has a strong 120 Hz and 1 kHz hum (reads as a machine);
"Sounds made by a fan.wav" and the "Bourne Garden" recordings are CC BY-SA (share-alike), not used.

# Audio v2 sounds (media/sfx/v2, built by make_sfx_v2.py)

All real recordings, Creative Commons 0 (licence checked on each sound page 2026-11-05). CC0 needs no credit; listed here for the
record. Files are Freesound's HQ previews, fetched with a generic User-Agent into src/freesound/ (re-downloadable from the page).
No ElevenLabs sound, no BigSoundBank, no CC BY-SA. Each cut checked with the AST classifier (MIT/ast-finetuned-audioset-10-10-0.4593).

| Source | Link | Author | Licence | Cut, treatment, cue |
|---|---|---|---|---|
| Knife, Chopping | https://freesound.org/s/757214/ | HenKonen | CC0 | 8.52 to 9.25 s, two chops, hp 120, lp 9 kHz; 0.00 (stops as the door creaks). AST "Chopping (food)" |
| wooden door creak8 | https://freesound.org/s/806587/ | Alpaca_Audio | CC0 | 0.05 to 2.05 s, one dry creak, steep 600 Hz high-pass; 0.33 (heard from 0.43). AST "Creak" top |
| 01-20 Footsteps, Tile, Slippers, Slow Pace | https://freesound.org/s/260120/ | SpliceSound | CC0 | four single steps (0.80, 1.42, 2.68, 4.00 s); 2.00, 2.62, 4.15, 8.42, far ones darker. AST "Walk, footsteps" |
| Paper Rustling 1 (Newspaper) | https://freesound.org/s/471903/ | Sheyvan | CC0 | dip 1.86 to 2.50 (19.22), shake back up 8.76 to 9.66 (24.88), snap 17.78 to 18.20 (29.30). AST "Crunch/Crumpling/Crack" |
| room-bed.wav | ours (numpy, seeded) | | ours | v1 recipe, 30.5 s; the far traffic wash fades in only after 3 s so the opening is a quiet house |

Every foley cut gets the same light small-room reflections (aecho 11 and 23 ms) so they share one room.
Rejected: kyles "door wood creak open slow" (CC0, 637484): its hinge squeak classified as "Meow" 0.42; other squeaky doors read as
meow, music or siren. Raw 806587 also scored "Fart" 0.51 as second label; the 600 Hz high-pass took it to 0.11 (Creak 0.36 on top).
Tile slipper shuffle 272092 (noise floor -30 dB, no separate steps), "Walking in slippers" 378138 (knocks and thumps),
slippers dragging 369887 (classified "Zipper"). Vampirella17 "Newspaper Reading" (82427): realistic but its moves are faint (-40 to -60 dB), Sheyvan's are fuller.
v1 sounds (paper-*.wav from Commons book paper, room-bed.wav) stay for audio-v1.

# Audio v6 music (CC BY 4.0, Kevin MacLeod, incompetech.com; caption credit needed)
"The Other Side of the Door" (suspense, 0 to 8.06 s) and "Sneaky Adventure" (comic, from 10.55 s). Neither used in an earlier reel.
