# Reel 16: blind reading test of three openings (text only)
Worker agent: never call the advisor, start no other agents. Paths from `projects/reel16-kitne-aaye/`. Commit nothing. Tell no reader that there are other versions.
Base: `qa/cause-test-v16/` (`A.txt`, `QUESTIONS.txt`, `ask.sh`; the same 8 readers, each from an empty folder with only the text). Its result is version A (today's hook, "100 din pehle"): do not run it again.
1. New folder `qa/hook-test/`. Three texts, all the same as v16's `A.txt` from the 82 on, only the opening differs, from `director/HOOK-OPTIONS.md` part 2: `B.txt` ("3 mahine pehle" on the table), `C.txt` (no hook, starts on the 82; fix any later sentence that needs the hook), `D.txt` (another morning at the same door, then the 82). Write only what is SEEN and HEARD, no meaning.
2. Same questions, plus these, placed so they steer nothing: after the reader has answered everything else: "What do you think in the first 5 seconds, and would you keep watching?", "How do the first picture and the last picture belong together, if they do?", "Which moment did not fit in time or did not make sense?"
3. Run the readers beside each other (up to 6 at once), not one after the other.
4. `RESULT.md`, max 16 lines: a small table A (from v16), B, C, D: took his own life %, score, stay after 5 s, who stumbled on the date or the result, who joined opening and ending. Then what surprised you, in the readers' own words. Numbers as they are; say plainly that text readers cannot judge a picture's first seconds well.
Reply only with the path of `RESULT.md`.
