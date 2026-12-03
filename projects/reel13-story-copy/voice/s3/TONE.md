# Scene 3 voice tone: direction (2026-12-02)

Scene 3 = reference 54.4 to 96.0 s, the dark kitchen: Maa hands him tomorrow's tiffin and admits she cannot see.
Words approved by Sourabh 2026-12-02 (unchanged here). Voices: MAA = cast key `MUMMY` (Kahani, the lead's mother in
many reels and the Thoda Waqt mother; Sourabh confirmed 2026-12-02: no new mother voice). BOY = `LEADKID` (Adik M).
Model and stability from cast.json (`eleven_v4`, 0.0 creative). Each take is its own request, one line.

## The reference (stem `ref/stems/htdemucs/audio44/vocals.wav`, `tone/ref.jsonl`, Whisper word times)
| Line | Ref words (s) | Ref spoken span | Pauses inside | Pitch / spread | Stress (p95-p30) |
|---|---|---|---|---|---|
| 1 Maa "Here's your lunch, son." | 61.24-62.70 | 1.5 s | none | 149 Hz / 7.3 st | 13.5 dB, small lift on "lunch" then falls |
| 2 Maa "I'm sorry. / It burned again yesterday, didn't it? / My eyes. / I can't see properly anymore." | 63.16-72.60 | 9.4 s | 0.3, 1.6, 0.7 s | 176 Hz / wide (crying breaks) | 14.0 dB |
| 3 Boy "It's okay, Mom. / It was good. / Really." | 78.22-81.70 | 3.5 s | 0.2, 0.4 s | 315 Hz | 8.6 dB (flat, held level) |
| 4 Boy "Thank you, Mom." | 84.48-85.54 | 1.1 s | none | 290 Hz / 5.7 st | 25.8 dB (a soft word then a breath) |
| 5 Maa "Thank you, son." | 88.64-89.74 | 1.1 s | none | 149 Hz / 6.5 st | 13.7 dB, rises at the very end (a catch) |

The reference mother is a lower voice than Kahani (~215 Hz), so absolute pitch is not a target: the targets are the
spoken span (within about 30% of the reference phrase, line 2 may run longer if the pauses are the pauses), pitch
spread small (no sing-song), and loudness stress modest (12 to 18 dB). Flags: **happy** = Maa median over 260 Hz or the
boy over 235 Hz (cast note: a cheerful Adik read jumps to 235-360 Hz); **flat** = spread under 3 st and stress under
8 dB; **rushed** = span under 70% of the reference.

## Line 1: MAA, S3-02, "Le beta, tera tiffin."
- **Intent:** give her son his food. She does not know he was shamed today.
- **Attitude:** warm, plain, tired at the end of the day. Not sad yet: the sadness starts on line 2.
- **Stress:** "tiffin" a little, the line falls at the end like a hand held out. Pace about 1.5 s.
- Takes: t1 `[warmly]`; t2 `[softly]` with a small "..." after "beta"; t3 `[tired] [warmly]`.

## Line 2: MAA, S3-03, "Maaf karna beta... kal bhi jal gaya tha na? Meri aankhein... ab theek se dikhta nahi."
- **Intent:** apologise, and admit the thing she has been hiding. She never presses him: "na?" is her guessing, not
  asking him to confirm (memory: mother never adds guilt).
- **Attitude:** ashamed and tender. It breaks as it goes: four phrases, long pauses, a swallow before "Meri aankhein",
  the last phrase almost a whisper but still face to face (no whisper tag: [softly], [sad], [emotional], [hurt], "...").
- **Stress:** "Maaf" (soft), "kal bhi" (again), "aankhein" (the break), "dikhta nahi" (falls away).
- **Pauses:** about 0.3 s after "beta", 1.5 s after "na?", 0.7 s after "aankhein". Target span 9 to 12 s.
- Takes: t1 `[sad]` + `[swallows]` before "Meri" + `[softly]` on the last phrase; t2 `[emotional]` with `[pause]` at each
  break and `[gulps]`; t3 `[hurt]` with `[sighs]` before "Meri" and "Meri... aankhein..." split.

## Line 3: BOY, S3-04, "Koi baat nahi, Mummy. Achha tha. Sach mein."
- **Intent:** a kind lie to protect her. He was laughed at for that food today.
- **Attitude:** low, soft, holding back tears. A small forced brightness on "Achha tha" (he tries), a catch before
  "Sach mein". Never bright, never happy (Sourabh's rule for Adik).
- **Stress:** "Achha" lifted a little, "Sach mein" quiet and firm. Target span 3.2 to 4.5 s.
- Takes: t1 `[softly]` then `[sad]` and `[gulps]` before "Sach mein"; t2 `[sad]` with "..." after Mummy and a `[pause]`;
  t3 `[sad]` with `[forced smile]` on "Achha tha" and `[swallows]` before "Sach mein".

## Line 4: BOY, S3-05, "Thank you, Mummy."
- **Intent:** take the tiffin; thank her for tomorrow's food knowing it will burn again.
- **Attitude:** soft, close to tears, steady. Span about 1.1 to 1.5 s.
- Takes: t1 `[softly]`; t2 `[sad]` with "Thank you... Mummy."; t3 `[emotional]`.

## Line 5: MAA, S3-06, "Thank you, beta."
- **Intent:** she found his cheek by touch; she knows he lied for her.
- **Attitude:** moved, a held breath, the end catches. Span about 1.1 to 1.6 s.
- Takes: t1 `[emotional]`; t2 `[inhales]` `[emotional]` (the held breath); t3 `[softly]` with "Thank you... beta."

## Result (recorded 2026-12-02, page `voice/s3-takes.html`)
Picks by the numbers (Sourabh picks by ear): line 1 **maa1-t1**, line 2 **maa2-t2**, line 3 **boy3-t5**, line 4
**boy4-t1**, line 5 **maa5-t2**. Open issue: Adik goes breathy (0% voiced, a near-whisper) from "Achha tha" on in 7 of 8
line 3 takes, whatever the tags ([softly], [sad], [low voice], [holding back tears], [forced smile]); `[low voice]` alone
gave a full whisper (t6), and on Kahani `[softly]` / `[low voice]` on a short line also whispered. Take 5 is the only one
with "Achha tha" voiced. Flags: boy4-t3 252 Hz (happy side). Credits 28,478 before, 27,918 after 21 takes (560, 1.9%).
