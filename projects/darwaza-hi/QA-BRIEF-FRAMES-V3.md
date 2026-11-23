# Brief: visual QA of the 49 frames waiting for review (Darwaza v3)

Worker agent: never call the advisor. Do not draw or edit images. You are the independent eye Sourabh trusts while
he is away; the orchestrator will approve or reject in Studio from your report.
Load `continuity-check`, `reel-expression`, `reel-qa` (its frame rules), `reel-direction`.

List the frames to review: `curl -s http://127.0.0.1:4747/api/boards/darwaza-hi--board` (status needs_approval), or
`node studio/cli.mjs status projects/darwaza-hi/board`. Files in `projects/darwaza-hi/board/frames/`. For each, read
its konte panel note (`board/konte.json`) and judge at FULL size (crop faces and hands):
- does it show what the note and `board/V3-PLAN.md` say (camera, action, face recipe, which hand, the beat);
- continuity with the frame before and after (her clothes, shawl, glasses and the crack, the wound's stage: lump the
  first night, dark scab and bruise days later; the sweater; the plates; the parcel; the door side; the light);
- Sourabh's standing rules: truly old Mummy, sad and hopeless where planned, eyes open when she smiles; the house
  lived in and, in the days and the ending, clearly GONE OFF (dust, dead plant, cobweb, slips under the door) so it
  reads on a phone; no blood; hands five fingers; nothing important in the bottom 20 %; the focus action reads right.
- Known open items to check: S3-A3a (wet-looking lane), S3-07j (glasses crack too small), S3-07f (weak parcel shadow),
  H-07 (is her face and bump readable, she is small), E3-03c/c2 (his plate in its old spot after the push), the days
  and zoom-out frames (enough neglect?).
Write `projects/darwaza-hi/reviews/qa-frames-v3.md`: a table frame | PASS or FIX | reason | exact fix instruction for
the drawer (what to change, what to keep). Be strict on what the viewer's eye goes to; let small background things
pass. Reply with one line: the file path and the count of FIX.
