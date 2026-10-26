# Expression test: "Ten minute" (lead, ~30 s, test only, not a reel)

Purpose: see how the LOCAL model (Z-Image-Turbo + lead LoRA v2 on the Mac, FLUX.2-klein for edits) carries one
character through six emotions in one continuous line, with blinks, brows and mouths. Not for posting; no AI
feature, no narrator, no CTA.

Place: railway platform at night, he sits on a steel bench, a packed bag beside him, two tickets in hand. Station
announcements far off, a train idling on the next track, a fan overhead. Framing waist-up, at most half the frame,
platform always visible. Phone to his ear the whole call (we hear only him).

Voice: BETA's voice (Chinku) as a stand-in. The lead has no voice of his own yet.

| # | Emotion | Line (romanized) | Face and action |
|---|---|---|---|
| 1 | excited, warm | Haan bhai, bol! Main toh station pe hoon, kab se. Tickets bhi mere paas hain. | big easy smile, lifts the tickets |
| 2 | confused | Kya? Matlab... tum aa nahi rahe? | smile drops, brows pull together, eyes go to the side |
| 3 | irritated, rising | Bhai, three months se plan bana rahe the! Chhutti li maine, paise bachaye... | sits forward, jaw tight, brows down |
| 4 | angry, fast | Aur tum mujhe abhi bata rahe ho? Train ten minute mein hai! Ten minute! | hard glare, shonen anger, half stands |
| | | # HOLD 1.2 s: silence, the announcement echoes | anger drains, he sits back down |
| 5 | hurt, quiet | [sighs] Nahi... theek hai. Koi baat nahi. Main samajh gaya. | eyes lower, brows up in the middle, lips pressed |
| 6 | hurt, choked | Bas... ek baar pehle bata dete, toh achha lagta. | looks at the two tickets, eyes shining (no tears) |
| 7 | resolve, small smile | [exhales] Chalo. Main akela hi jaata hoon. Photo bhejunga. Jealous mat hona. | stands, bag on shoulder, crooked half smile |

About 67 words, roughly 30 to 33 s with the hold.

## How it will be built (all images local)
1. Voice: ElevenLabs, one full take of the whole call (Chinku, v4, emotion tags as above).
2. Base frame: LoRA v2 (step 2500) on the Mac, standard prompt + platform scene. Pick one good base.
3. Expressions: FLUX.2-klein edits of that SAME base (only the face changes) for 6 key faces + 1 to 2 inbetweens
   at each turn, so pose and background stay put. Plus a stand-up pose for line 7.
4. Per key face: 4 mouths (closed, half, open, wide) and 3 eye states (open, half, closed), klein edits.
5. Timing: mouths from the voice (current flap) AND Rhubarb, two renders side by side; blinks every 2 to 5 s and on
   each turn; brows change a few frames before the mouth.
6. Render with HyperFrames, review, then you see the MP4.

## Weak spot, said up front
The local model has never been asked to keep one exact face across ~40 small edits. If klein drifts the face or
the gold eye between mouth frames, the lip flap will flicker; that is the main thing this test finds out.
