# Instagram Edits for Mac and its MCP server

Researched 2026-11-09. Question: does Edits desktop (and its MCP link) help our pipeline?

Source labels used below:
- **[app]** read from the installed app on this Mac (Info.plist and text strings inside the program file). Not launched, not logged in, nothing changed.
- **[Meta]** Meta's own pages (edits.instagram.com, Instagram help center).
- **[press]** news coverage (TechCrunch, 9to5Mac, iClarified quoting The Verge).
- **[community]** unofficial GitHub repos and blogs.

## Verdict

Small help, not a pipeline change.

- The MCP server is **official and built into the app** [app]. Claude Code can drive it. But everything it does (cuts, keyframes, text, colour, mix, export) our ffmpeg/HyperFrames pipeline already does in code, and it cannot draw, lip flap or voice.
- **Its music library is a dead end for us.** Licensed songs are cut off past 60 s on export and past 90 s of one song on share [app]. Our reels run 1 to 3 min and also go to YouTube. Royalty-free Meta music is reported to be licensed for Meta apps only [community], so it cannot go to YouTube Shorts either. Keep the CC BY tracks.
- **Worth one test:** auto captions in Hindi or Hinglish [app], and the loudness and silence tools, as a cross-check. Open question: whether Hinglish captions come out in Latin script (our on-screen rule) or Devanagari.
- **Posting:** keep our current path (app or Graph API). Edits can post and do trial reels, but posting is Sourabh's action anyway.

## 1. What Edits desktop is

**Facts**
- Launched **2026-11-05**, free, **macOS only, Apple silicon (M1 or later)**, Instagram login required. No Windows [Meta, press].
- Features listed by Meta: multi-track timeline, keyframes, waveforms, colour wheels and curves, your own LUTs and fonts, "unlimited automatic captions", several aspect ratios, 4K export with no watermark, Instagram's "licensed and royalty-free audio libraries", "publish directly to Instagram" [Meta].
- Press adds: tagging, location and trial reels when posting; audio and text styles saved on mobile carry over; **editing one project on both phone and Mac is not there yet**; weekly updates promised [press].
- Edits product lead Matthew Simari told The Verge that it ships "a MCP for all the tools within Edits Desktop" and that you can plug in your own agent, including Meta's Muse [press, via iClarified]. Meta's own desktop page does not mention MCP [Meta].

**On this Mac** [app]
- Installed: `/Applications/Edits.app`, bundle `com.burbn.basel.mac`, version **454.0.0** (build 1106192771), signed by Meta (team 777W53UFB2), needs macOS 15.1+, binary dated 2026-11-03.
- Updates itself through Sparkle (installed from the website .dmg, not the App Store).
- A sandbox folder `~/Library/Containers/com.burbn.basel.mac` exists from 2026-11-07, so it has been opened once.

## 1b. The MCP server

**Official, inside the app** [app]. The app's own text says:
- Settings > Automation > "Enable Automation Server": "Lets external MCP clients control Edits on this Mac over a local connection. Keep the access token private: anyone with it can edit projects while the server is on."
- "Connect an AI client": ready-made commands for **Claude Code** (`claude mcp add --transport http --scope user ...`), **Codex** (`codex mcp add ...` with a `METAPILOT_TOKEN` env var) and Meta's **Muse**.
- Local only (127.0.0.1), MCP Streamable HTTP, bearer token kept in the Mac keychain. Server name `metapilot-native`. Meta can switch it off remotely ("disabled by MobileConfig kill switch").
- The tool list changes with the screen: a small home set, a large editor set once a project is open. Community repos count 274 editor tools [community, not counted by us].

**What the tools do** (from tool descriptions in the app) [app]
- Timeline: import a file from disk, place, split (up to 1000 cuts in one call), trim, move, duplicate, speed and speed ramps, reverse, transitions, keyframes with easing, crop, mask, mirror, picture in picture, split screen, auto reframe on faces.
- Look: filters, effects, LUTs, full colour grading (wheels, curves, HSL).
- Text and captions: add/style/animate text, import fonts, **generate captions from the audio** (language list includes `hi` Hindi and `hi_en` Hinglish), edit, split, merge, restyle captions, highlight words.
- Audio: search and add library music (filter "royalty-free or licensed"), search and add sound effects, volume, fades, auto ducking, beat markers, text to speech, **integrated loudness (LUFS) and peak**, silence detection, "quietest 10 ms" for cutting between words, voice isolation and EQ.
- Checking: screenshot of the window, render any frame or a frame strip, detect shot cuts, detect faces.
- Output: "Export the current project to a video file", encoder settings, export progress, and "Share the open project to Instagram".

**Can the agent post?** Unclear, untested. The share tool exists, but the app also has "action not allowed in public MCP mode" and confirmation steps for destructive actions [app]. A community repo says no posting or trial reels go through the server [community]. It does not matter for us: "Nothing posts itself" is a hard rule.

**Community add-ons (all unofficial, not affiliated with Meta)**
- `iamjeeth/claude-edits-skill`: a Claude Code skill and client. Notes: Edits only reads files inside its sandbox (`.../com.burbn.basel.mac/Data/tmp/`), export silently fails unless resolution, aspect and quality are set together, licensed music capped at 60 s.
- `faisalkhanzemi/insta-edits-for-claude` (`pipx install insta-edits`): a stdio bridge; works around the tool list changing without notice to the client.
- `lionmir/instagram-edits-desktop-skill`: skill for Claude Code and Codex.
None is needed: Claude Code can connect to the built-in server directly.

**Risks**
- Terms of service: this is Meta's own feature on our own Mac, not scraping or a bot on Instagram, so no ban risk we could find. The risk would only appear if we automated posting or engagement through other routes.
- The setup command puts the token in shell history. Anyone with the token can edit projects while the server is on. Turn the server off when not in use.
- Weekly updates: tool names and behaviour can change under us.
- Mac sandbox: every asset must be copied into the app's container first.

## 2. Music and audio

**What is offered**: Instagram's licensed music library (popular songs), Meta's royalty-free Sound Collection, and a sound effects catalog [Meta, app].

**Limits found inside the app** [app], quoted:
- "Videos with more than 60 seconds of licensed audio will be saved to your computer without music."
- "Videos with more than 90 seconds of the same song will be shared to Instagram without music."
- "One or more licensed songs can't be saved to your computer and will be removed from the exported file."
- "Music from the Edits library isn't available for features yet."

**Licence terms**
- Instagram Music Guidelines: "The music available in our library is intended for personal, non-commercial use." and "The content in Sound Collection can be used for commercial purposes such as ads." [Meta]
- Sound Collection is licensed for use **in content on Meta products only**; it does not travel to YouTube [community/blogs; Meta's own terms page could not be fetched, so treat as likely, not confirmed].
- Licensed songs can be muted later if Meta's deals change [Meta help page, per search summary].

**What this means for us**
- 1 to 3 min story reels with music running under the whole reel: licensed songs drop out past the 60 s / 90 s caps. Unusable.
- Same reel goes to YouTube Shorts and Facebook: Meta music would need a second mix for YouTube. Our CC BY tracks already work on all three, with the caption credit.
- Our rule: sounds from free libraries, music Kevin MacLeod / Scott Buckley CC BY. Edits sound effects would be a new source with Meta-only terms; not worth it.

**Does trending or library audio help reach?** No primary evidence found. Mosseri's widely reported Reels signals are watch time, likes per reach and sends per reach [blogs quoting him, not verified at source]. Claims that trending audio is boosted come from marketing blogs only. For a narrated story reel the audio page link brings little anyway: nobody reuses our dialogue track as a sound.

## 3. Other features

| Feature | Status | Use for us |
|---|---|---|
| Auto captions | Yes, Hindi and Hinglish in the language list [app] | Maybe. We show no subtitles now (on-screen text rule), but could test as a QA transcript or for a captioned variant. Script of Hinglish output unknown. |
| AI tools | Strings for "Animate image", Meta AI "Restyle", Super Resolution upscale, Green Screen layout [app] | No. Image-to-video motion is banned by our rules; frames are already native 9:16; no green screen in a drawn film. |
| Text to speech | Yes [app] | No. Voices are ElevenLabs cast only. |
| Templates, effects, text styles | Yes [Meta, app] | Low. Our look is our own; Instagram templates would make reels look generic. |
| Loudness / silence / cut points | Yes, via MCP [app] | Small. A second opinion next to our ffmpeg loudness check. |
| Insights / analytics | Not confirmed on desktop | No. We read numbers live from the Graph API (reel-analytics skill). |
| Draft sync with phone | Not yet; only saved audio and text styles sync [press] | No. |
| Direct posting, trial reels, tagging, location, custom cover | Yes, from the share sheet [press, app] | Same as the Instagram app. No new ability. Posting stays Sourabh's action. |
| AI label | App text: "AI was detected in your media, so an AI label will be shown" [app] | Note only. Same detection likely applies via the app or API. |

## 4. Where it would help, where not

**Could help (each one small test, optional)**
1. Import the final MP4 into Edits through MCP, run Hinglish auto captions, read back the transcript: a cheap check that each line is heard as written.
2. Use its LUFS and silence tools as a second loudness check before posting.
3. A one-off reel that is truly under 60 s and Instagram only could use a library song. Our story reels are not that.

**Will not help**
- Drawing frames, lip flap, camera moves, voices, the sound mix, the cover: all stay in our pipeline.
- Music: caps and Meta-only licence; CC BY stays.
- Reach: no evidence that editing in Edits or using its audio boosts reach.
- Posting: no new capability, and posting is not automated by rule.

**Risk summary**: low. Official local server, no account risk found. Costs are time (sandbox copies, changing tool list) and the token. Do not turn the server on unless we run a test.

## Sources

Verified first hand:
- The installed app: `/Applications/Edits.app/Contents/Info.plist` and strings in `/Applications/Edits.app/Contents/MacOS/Edits` (read 2026-11-09).
- Meta, Edits for Mac page: https://edits.instagram.com/desktop/
- Instagram Music Guidelines (English): https://www.facebook.com/help/instagram/402084904469945?locale=en_US

Press:
- TechCrunch, 2026-11-05: https://techcrunch.com/2026/11/05/instagram-brings-edits-to-desktop-to-take-on-capcut/
- 9to5Mac, 2026-11-05: https://9to5mac.com/2026/11/05/instagram-launches-edits-for-mac-with-multi-track-video-editing-and-4k-exports/
- iClarified (quotes The Verge interview with Matthew Simari): https://iclarified.com/103303/instagram-launches-free-edits-app-for-mac-with-4k-exports-and-ai-agent-support
- The Verge (could not fetch directly): https://www.theverge.com/tech/1027444/instagram-edits-desktop-ai-agents-muse-mcp

Community (unofficial):
- https://github.com/iamjeeth/claude-edits-skill
- https://github.com/faisalkhanzemi/insta-edits-for-claude and https://pypi.org/project/insta-edits/
- https://github.com/lionmir/instagram-edits-desktop-skill

Blogs (secondary, for licence and reach claims):
- https://usethirdchair.com/blog/meta-sound-collection-explained-for-music-licensing-teams
- https://hellothematic.com/music-rules-tiktok-instagram-youtube/
- https://dataslayer.ai/blog/instagram-algorithm-2025-complete-guide-for-marketers
