## r14o: PASS

- master `darwaza-r14n-pic.mp4` (4019 frames) > `darwaza-r14o-pic.mp4` (4019 frames, change +0)
- replaced (master frames): [2358, 2507) by `o-2358-2507.mkv` (149 f); [2537, 2581) by `o-2537-2581.mkv` (44 f); [2656, 2684) by `o-2656-2684.mkv` (28 f); [2819, 2843) by `o-2819-2843.mkv` (24 f); [2959, 3034) by `o-2959-3034.mkv` (75 f); [3292, 3316) by `o-3292-3316.mkv` (24 f); [3364, 3529) by `o-3364-3529.mkv` (165 f); [3876, 4010) by `o-3876-4010.mkv` (134 f)
- re-encoded GOP spans (master frames): [2358, 2507) > 149 f, [2537, 2581) > 44 f, [2581, 2684) > 103 f, [2759, 2848) > 89 f, [2959, 3063) > 104 f, [3292, 3360) > 68 f, [3360, 3544) > 184 f, [3869, 4019) > 150 f
- master frames outside the spans that differ from their (shifted) frame: **0**
- video packets outside the spans not bit-identical (pts shifted by the length change): **0**
- frames inside a span but outside the replacement (codec only, max/mean): 248 [(2581, 34, 1.52), (2582, 26, 1.52), (2583, 31, 1.52), (2584, 21, 1.52), (2585, 18, 1.52), (2586, 27, 1.53), (2587, 29, 1.53), (2588, 28, 1.52)]
- audio packets equal to the master: **True**
- strip: `reviews/r14o/r14o-strip.png` (top row: master, every 6th frame of each replaced range; bottom row: the result, every 6th frame of each span)

## r14p: PASS

- master `darwaza-r14o.mp4` (4019 frames) > `darwaza-r14p.mp4` (4019 frames, change +0)
- replaced (master frames): [3292, 3316) by `p-3292-3316.mkv` (24 f); [3364, 3529) by `p-3364-3529.mkv` (165 f)
- re-encoded GOP spans (master frames): [3292, 3360) > 68 f, [3360, 3544) > 184 f
- master frames outside the spans that differ from their (shifted) frame: **0**
- video packets outside the spans not bit-identical (pts shifted by the length change): **0**
- frames inside a span but outside the replacement (codec only, max/mean): 63 [(3316, 13, 1.4), (3317, 25, 1.42), (3318, 30, 1.43), (3319, 22, 1.44), (3320, 22, 1.44), (3321, 23, 1.44), (3322, 32, 1.44), (3323, 37, 1.44)]
- audio packets equal to the master: **True**
- strip: `reviews/r14o/r14p-strip.png` (top row: master, every 6th frame of each replaced range; bottom row: the result, every 6th frame of each span)

