# Scene 1 batch plan (after the set masters pass)

Workers in herdr panes, one per camera group, each building its cuts end to end with the approved pilot methods
(prod/pilots/*/NOTES.md, video/s1-prod/*). Each cut -> render/cuts/<cut>.mp4. Checker after each group.

| Wave | Group | Masters | Cuts |
|---|---|---|---|
| 1 | G1 night verandah row | TOP-N, P2-N, SIDE-N | S1-03, S1-04, S1-05, S1-14, S1-15, S1-16, S1-22 |
| 1 | G2 night door | DOOR-N, LOW-N, WIDE-N, LATCH-N, HIGH-N | S1-01, S1-02, S1-17 (GIF), S1-18a, S1-18b, S1-19, S1-20, S1-21 |
| 1 | G3 night close and lane | BULB-N, LAP-N, FACE-N, POV-N, DOG-N, HAND-N | S1-08, S1-09, S1-10, S1-11, S1-12, S1-13, S1-23/24 |
| 2 | G4 morning A | P2-M, ROOSTER, PUMP, DOOR-M, CU-M, TOP-M, HAND-M | S1-26 to S1-33 |
| 2 | G5 morning B | ARRIVE, WHEEL, OTS, V-FACE, POV-M, CU-M | S1-34 to S1-41 (S1-38, S1-40 done in the pilot) |
| 3 | Assembly | all cuts | one scene comp + transitions + title (S1-42 pilot), sound re-timed (PRODUCTION-S1 section 6), reel-qa |

Limits (16 GB Mac): 3 workers at once, Codex --max-parallel 2 each (6 total), renders 1 Chrome worker each and only one
render at a time across workers (lock dir /tmp/s1-render.lock via mkdir). Rules: PRODUCTION-S1 "Notes from the pilots".
