# Splice dbg-echo: FAIL

- master `projects/reel14-darwaza/video/r14/darwaza-r14c-step1.mp4` (4981 frames), new `projects/reel14-darwaza/video/r14/work/dbg-echo.mp4`
- replaced frames [2143, 2228) (85 frames, 71.43-74.27 s); re-encoded GOP span [2143, 2305)
- frames that differ from the master: 162 (2143-2304)
- frames that differ OUTSIDE [2143, 2228): **77** (2228-2304; max/mean abs: {"2228": [34, 1.4282767489711934], "2229": [33, 1.4736656057098765], "2230": [29, 1.4791817772633744], "2231": [21, 1.4782622813786008], "2232": [38, 1.4925152713477365], "2233": [27, 1.4673074202674896], "2234": [26, 1.4624048353909465], "2235": [26, 1.466231674382716], "2236": [23, 1.4740825938786009], "2237": [28, 1.5007592271090535], "2238": [27, 1.5013662229938272], "2239": [25, 1.5010821759259259], "2240": [20, 1.519478845164609], "2241": [29, 1.4894000771604938], "2242": [28, 1.4927383937757202], "2243": [29, 1.4913683127572017], "2244": [18, 1.5167967142489711], "2245": [29, 1.513621238425926], "2246": [26, 1.519389949845679], "2247": [30, 1.521608957047325]})
- video packets outside [2143, 2305) not bit-identical: **0**
- audio: stream md5 master `MD5=a2b59b9ee4861f5db4b79f82a58de49c` new `MD5=a2b59b9ee4861f5db4b79f82a58de49c`; packet list (pts, size, md5) md5 master `3d8013c83ae1f7d6570e20c081129785` new `3d8013c83ae1f7d6570e20c081129785`: **equal**
- strip (before top, after bottom, every 4th frame of the range, the cut frames either side marked): `/Users/sourabh/Desktop/sourabh-anime/projects/reel14-darwaza/reviews/work/dbg-echo-strip.png`
- FAIL: 77 frames outside [2143, 2228) differ: [2228, 2229, 2230, 2231, 2232, 2233, 2234, 2235, 2236, 2237, 2238, 2239, 2240, 2241, 2242, 2243, 2244, 2245, 2246, 2247, 2248, 2249, 2250, 2251, 2252, 2253, 2254, 2255, 2256, 2257, 2258, 2259, 2260, 2261, 2262, 2263, 2264, 2265, 2266, 2267]
