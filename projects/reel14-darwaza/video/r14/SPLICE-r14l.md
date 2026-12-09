# Splice r14l: PASS

- master `video/r14/darwaza-r14k.mp4` (4243 frames), new `darwaza-r14l.mp4` (4243 frames)
- shots replaced (r14k frames): [1370, 1507) in GOP span [1364, 1521), [2098, 2210) in GOP span [2089, 2222), [2347, 2500) in GOP span [2340, 2500)
- frames that differ from the master: 437; all inside the shots: 389
- frames outside the shots but inside a re-encoded GOP span that differ (codec only, max/mean): 48 [(1364, 36, 1.58), (1365, 29, 1.56), (1366, 30, 1.55), (1367, 22, 1.54), (1368, 21, 1.56), (1369, 24, 1.55), (1507, 24, 1.69), (1508, 24, 1.72), (1509, 27, 1.67), (1510, 25, 1.67), (1511, 23, 1.66), (1512, 23, 1.73)]
- frames outside the re-encoded spans that differ: **0**
- video packets outside the spans not bit-identical: **0**
- audio packets (framemd5) equal to the master: **True**
- strip (before | after, every 6th frame of each shot): `reviews/r14/r14l-strip.png`
