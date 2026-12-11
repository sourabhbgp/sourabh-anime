# 100K thank-you: learnings (session 1, 2026-12-10)
- His no-instant-cuts rule must be in EVERY director brief, comedy too. It was missing, the director chose "all cuts hard", he rejected v1.
- Watch the joined video with sound (or have an agent do it) before showing him; contact sheets hide bad flow.
- Simple won: the merged two-director script confused him (3 jokes); the one-joke version was clear at once.
- Do not overdress the lead: an everyday errand gets everyday clothes; reuse an approved look.
- Two independent directors (Claude + Codex), own ideas first and ours second, gave the freshest ideas; their scores favour their own.
- Edits has real film songs (KGF "Salaam Rocky Bhai"): better than free tracks for a film-hero joke. Instagram only.
- Speed: agents spent 6 to 12 minutes writing prompts before any image; write the jobs file in the plan, then draw up to 6 in parallel.

# Session 2 (2026-12-10 evening, v2)
- "Python quit unexpectedly" popups (26 crashes, 21:50 to 21:52): OpenCV (cv2.remap) run inside forked Pool workers crashes on macOS, and the
  Pool restarts each dead worker, so one bug makes a popup storm. Cure: `cv2.setNumThreads(0)` before the Pool (now in anim/figlib.py, flow2.py).
  To clear popups: kill -9 ReportCrash (it holds the queue), then UserNotificationCenter and Problem Reporter.
- Dissolves between two faces ghost (four eyes). A dissolve works only when the two frames do not put a face over a face.
- GPU (AniSora/Wan2.2 I2V on Modal, about $1.45): the back-view walk came out good; chest and jacket shots failed. Use it for walks only.
- Verdict files must not differ from briefs only by upper/lower case: the Mac treats them as one file.

# Session 3 (2026-12-11, poster)
- One-off images: draw them live in his Chrome with ChatGPT, no worker agent. The agent took about 8 minutes and 7 images on ONE idea, which he
  then rejected; a 2x2 sheet of four ideas took about a minute. Ideas first as a sheet, then one full-size picture.
- Say it all in the picture: "100K" alone confused people; it must read "THANK YOU 100K FOLLOWERS".
- The whole story cast was his idea and the one he kept. Only one Sourabh (19) per picture.
- Physics, in words, in the FIRST prompt: who sits where, what each hand grips, what each foot stands on. Overloaded group scenes float people otherwise.
- Match the number of people, name each one, and re-count: the sheets dropped Maa twice and the purple-suit mother once.
