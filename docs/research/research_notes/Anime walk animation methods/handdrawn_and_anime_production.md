# Walks and full-body action in hand-drawn animation and Japanese TV anime production

Research date: 2026-10-24. Source quality is mixed. Most numbers come from secondary write-ups of the classic books, from Japanese animator blogs and from Sakuga Blog / ANN. The original books (Williams, Blair) were not opened directly. Flags are given inline.

## 1. Classic walk cycle structure (Williams, Blair): poses, drawings, timing, matching the pan

### Takeaway
A walk is two steps (one cycle). Each step is built from contact, down, passing and up, so the cycle has 8 key positions. A natural walk is about 12 frames per step at 24 fps (2 steps per second), giving a 24-frame cycle. On twos that is 12 drawings; on threes, 8. In an in-place walk the background must move exactly the planted foot's slide distance per frame, or the feet skate.

### Cited Findings
- Williams' "contact method": four basic poses (contact, down, passing, up). Each step starts and ends on contact, so one cycle has eight poses. - [Monmouth animation notes](https://animation.monmouth.edu/instruct/?p=351)
- Williams-style frame placement in a 24-frame cycle (one student's reconstruction): contacts on frames 1, 13 and 25; downs on 4 and 16; passing midway between contacts; push-offs on 10 and 22. Frame 25 equals frame 1, so it is left out of the loop. - [ecopeland blog](https://ecopeland.myblog.arts.ac.uk/2020/11/01/blocking-pass-walk-cycle-solid-posing-and-timing/)
- "Most people walk on 12s", meaning one step every 12 frames, about 2 steps per second at 24 fps. - same search set ([Monmouth](https://animation.monmouth.edu/instruct/animation/walk-cycle/))
- Secondhand version of Williams' timing chart: a 32-frame cycle (16 frames per step) is a leisurely stroll; a 16-frame cycle is a slow run or "cartoon" walk (sources disagree on 6 vs 8 frames per step); a 12-frame cycle is a run or very fast walk. - [Monmouth walk-cycle page](https://bluehawk.monmouth.edu/~wkoning/instruct/?page=General&show=1); [Blender Artists thread on ASK walks](https://blenderartists.org/t/walk-cycles-from-the-animators-survival-kit/578610). Caution: "12" sometimes means frames per cycle and sometimes frames per step. Check which one a source uses.
- Brian Lemay, drawing counts on twos: walk cycles are "usually 10 - 16 drawings long". 8 drawings on 2s gives a step every 8 frames (3 steps/s). 10 drawings gives 2.5 steps/s. 12 drawings gives 2 steps/s ("natural human walk"). 16 drawings gives 1.5 steps/s (stroll). A giant walks on 24 drawings, 1 step/s. - [Brian Lemay, Walk Cycle #1](http://www.brianlemay.com/animation/walkcycle1a.html)
- Lemay on the minimum: the 4 key poses alone on 2s give 6 steps/s; on 3s, 4 steps/s. Add one in-between per key (8 drawings): 3 steps/s on 2s, 2 steps/s on 3s. - [Brian Lemay](http://www.brianlemay.com/animation/walkcycle1a.html)
- Matching the pan: in an on-the-spot cycle the background pans "at identical distances to the slide distances of the contact foot". A planted foot must stay fixed until it lifts, or it reads as skating. - summarised in search results from [Animaker walk guide](https://www.animaker.com/hub/how-to-animate-a-walk-cycle/) and [Rusty Animator](https://rustyanimator.com/animation-walk-cycle/)
- Slide-and-repeat production method: mark each step's distance on a line at the feet, write slide notation in the camera column of the timesheet for that cel, and draw only key drawings A1 to A4. A slide with no height change looks wrong because the legs seem to stretch, so keep the head and body bobbing. - [Sakuga wiki: Walk cycle](https://sakuga.fandom.com/wiki/Walk_cycle) (seen as a search snippet; the page returned HTTP 402 when fetched)
- Sakuga wiki: "for someone calmly walking, 3s works fine", and some walk cycles use 5 or 7 in-betweens instead of 3. - [Sakuga wiki: Walk cycle](https://sakuga.fandom.com/wiki/Walk_cycle) (snippet)

### Inferences
- Simplest believable side walk, at 12 frames per step and 24 frames per cycle: 8 drawings on threes or 12 on twos. With the per-frame offset fixed, the background pan per frame = stride length / 12.
- Moving the pan at stride/frames-per-step keeps the planted foot locked to the ground. Any mismatch reads as foot sliding, the most visible walk error.

### Gaps
- The original pages of The Animator's Survival Kit and Preston Blair's "Cartoon Animation" were not opened. The frame placements above are secondhand. Blair's specific walk counts were not found.

## 2. Japanese TV anime pipeline and who draws walks; drawing counts, time per cut

### Takeaway
The pipeline runs storyboard (e-conte), layout, genga (key animation, with first and second key sometimes split), douga (in-betweens and clean-up), shiage (colour), then satsuei (compositing and camera). Walks are drawn by whichever genga animator holds the cut; a douga artist fills in the in-betweens. A typical TV episode has about 300 cuts and about 3,000 to 4,000 drawings. A simple cut takes a key animator 1 to 2 hours; running or fighting cuts take 1 to 2 days.

### Cited Findings
- Layout is "where animation is actually born": it turns the storyboard into the skeleton of the shot. - [Sakuga Blog, Layout crisis](https://blog.sakugabooru.com/2022/08/05/the-layout-crisis-the-collapse-of-animes-traditional-immersion-and-the-attemps-to-build-it-anew/)
- Genga are line drawings of key poses that set acting and timing. Douga artists trace or clean the genga and draw the missing frames following the timing and spacing notes. - [Sakuga Blog glossary: In-betweens](https://blog.sakugabooru.com/glossary/in-betweens/); [Animation Cel glossary](https://animation-cel.com/glossary)
- Satsuei (photography) merges every department's elements into one picture and filters it; the name dates from when real cameras were used. - [Sakuga Blog glossary](https://blog.sakugabooru.com/glossary/page/2/); [Gundam Unofficial process glossary](https://www.gundamunofficial.com/production/process.html)
- Shiage is colouring after clean-up, between douga and satsuei. - [Japan Animation Production Vocabulary](https://allanimangas.medium.com/japan-animation-production-vocabulary-list-full-glossary-a2d5863f5b79)
- Some studios split genga into first key (daiichi genga) and second key (daini genga). - same glossary; also [Sakuga Blog, Fragmentation of anime production](https://blog.sakugabooru.com/2019/08/31/the-fragmentation-of-anime-production-too-many-cooks-spoil-the-broth/)
- About 300 cuts per typical TV episode. - [Animanga wiki: Cut](https://animanga.fandom.com/wiki/Cut); [washiblog production guide](https://washiblog.wordpress.com/2011/01/18/anime-production-detailed-guide-to-how-anime-is-made-and-the-talent-behind-it/)
- Drawings per episode: "most episodes ... are allowed between 3,000 and 4,000 drawings". FMA: Brotherhood ep 19 had about 10,000 and Angel Beats ep 1 over 11,000 (weak source: an old forum thread quoted in search results). Another blog gives ~3,000 typical and 5,000 to 8,000 for high-action shows. - [animesuperhero forum thread](https://animesuperhero.com/forums/threads/lets-sakuga-the-animation-discussion-thread-probable-spoilers.5236641/); [autoweeb cost blog](https://autoweeb.com/blog/anime-production-cost-calculator); [34th Street Magazine](https://www.34st.com/article/2021/10/japanese-anime-production-attack-on-titan-mappa-wit-studio-controversy-animators-freelancers-exploitative-labor-practices) (~3,000 per 20-minute episode)
- TV shows are often "shot on threes", which cuts cel count to a third and is not very noticeable, depending on the motion. - [ANN Lexicon: Shot on threes](https://www.animenewsnetwork.com/encyclopedia/lexicon.php?id=61)
- Genga pay and time: about ¥4,000 per cut (side-job genga animator). A simple cut takes 1 to 2 hours; complex cuts with running or fighting take 1 to 2 days. - [Otaku USA](https://otakuusamagazine.com/japanese-animator-two-days-work-earned-less-than-40/) (citing a Spa! interview). Other reports give $20 to $40 per cut. - [ANN #AnimationPaidMe](https://www.animenewsnetwork.com/interest/2020-06-10/animators-reveal-global-disparities-in-earnings-with-animationpaidme-hashtag/.160460)
- In-betweeners are paid "200~400 JPY" per drawing and average ¥92,500 a month. 88.2% of new animators work over 200 hours a month. - [Sakuga Blog, Struggle of novice creators](https://blog.sakugabooru.com/2018/03/07/the-struggle-of-animes-novice-creators/)

### Inferences
- By the cited hourly figures, a plain walking cut (one cycle, slid) is at the "simple cut" end for the key animator. The key animator draws the 2 contact keys of the cycle and the douga artist adds the in-betweens. A walk that turns, travels toward camera or carries acting moves toward the "1 to 2 days" end.
- At ¥200 to 400 per douga drawing, an 8-drawing walk cycle costs about ¥1,600 to 3,200 in in-betweening.

### Gaps
- No primary source (JAniCA, studio data) was found for drawings per episode. The 3,000 to 4,000 figure is consistent across secondary sources but weakly sourced.
- No source gives person-hours for a walking cut specifically.

## 3. TV anime shortcuts for walking

### Takeaway
Anime's standard cheap walk runs on threes with 3 to 5 in-betweens per step (8 to 12 drawings per cycle). Further savings come from sliding or follow-panning the background behind a looping cycle, banking cycles for reuse, cutting the frame so the legs never show, and pushing crowds and extras to 3DCG. Rotoscoping exists but is a stylistic choice (Aku no Hana), not a saving.

### Cited Findings
- Japanese practice for a walk: on threes with 3 in-betweens per step ("3コマ中3"). Two keys plus 3 in-betweens times two gives an 8-drawing cycle (4 per step). One blog says "3コマ中3" is old-fashioned and that 4 or 5 in-betweens ("3コマ中4", "3コマ中5") is now mainstream. - search summary of [lapislazuli2019 blog](https://ameblo.jp/lapislazuli2019/entry-12500750595.html) and [saraemi: "8枚の絵で作れる歩き"](https://saraemi.com/1608walk/)
- Animator Ando Masashi's "中3枚の歩き" (walk with 3 in-betweens) is a long-standing reference for background characters and everyday acting, about 20 years old. - [lapislazuli2019 blog](https://ameblo.jp/lapislazuli2019/entry-12500750595.html)
- Spacing rules from a working animator: travel in the direction of movement is mostly even spacing ("ほとんど均等割りで構いません"); easing goes only on hands and feet; don't overdo the up-down bob. In in-place, slide and follow walks, foot-contact positions are evenly spaced. An in-place walk has vertical motion only. For slide walks, draw the same motion as a normal walk and change only the contact positions. In follow shots, include one drawing where a limb overlaps the body line, or the legs seem to reverse. - [lapislazuli2019 blog](https://ameblo.jp/lapislazuli2019/entry-12500750595.html)
- In a SPY×FAMILY walk, the child walks "3コマ中4" and the adult beside her walks "3コマ中11" (about twice the in-betweens), so their steps sync. - [tekagami note](https://note.com/yodakanohoshi/n/n9b62fd2ef003)
- Run tip: with only 2 in-betweens on threes, don't draw airborne poses, or the run looks like "ぴょんぴょん跳ねている" (hopping) instead of moving forward. - [lapislazuli2019 blog](https://ameblo.jp/lapislazuli2019/entry-12500750595.html)
- Bank system (Tezuka, Astro Boy, 1963): close-ups, walking shots and lip-sync footage were kept and catalogued, and a coordinator matched them to new storyboards. One episode drew on footage from nine earlier ones. Budget was about ¥550,000 per episode, later ¥750,000. Mouths were cycled on separate cels in three positions over a held head. - [Sadao Tsukioka, The Bank System](https://sadao-tsukioka.com/en/posts/bank-system/); [petoncanvas on Tezuka](https://petoncanvas.com/blog/why-anime-looks-flat-tezuka-budget/)
- Limited animation in general: walk cycles are reused, and only part of a character moves while the rest holds (a hallmark of the style). - [Garagefarm: Limited animation](https://garagefarm.net/blog/limited-animation-what-is-it); [Pixune](https://pixune.com/blog/what-is-limited-animation/)
- 3DCG extras fill background crowds "that don't attract attention" (BOFURI and Onimai cited as examples). - [MAL 3DCG analysis stack](https://myanimelist.net/stacks/24339)
- Aku no Hana (2013) was rotoscoped throughout from live-action footage, a stylistic choice that is harder than drawing from the manga. - [Otaku Mode: Aku no Hana](https://otakumode.com/news/517d050b1581fd0b6d004bf3/AKU-NO-HANA)

### Inferences
- Cutting the frame above the waist so only the bob and arm swing show (no legs, no foot contact to lock) is a widely known anime habit, but I found no citable source. Treat it as practitioner knowledge. It removes the hardest part of a walk: feet locked to a moving ground.
- Walking out of frame and cutting on the exit is also common practice; no source was found.
- For a one-person channel: one 8-drawing side cycle on threes ("3コマ中3"), looped while the background slides at stride/12 per frame, is the industry's own cheapest believable walk.

### Gaps
- No sourced statistics on how often bank footage is reused in modern TV anime. Since the move to digital it is mostly reuse of digital assets, but that is undocumented here.
- No source found on the "upper body only" framing convention.

## 4. Camera moves without more drawings: PAN, T.U./T.B., follow, slide, multiplane, harmony; "feet then tilt up"

### Takeaway
Most anime camera moves are done in satsuei by moving the camera over large or long held artwork: pans and follows over oversized backgrounds, T.U./T.B. (truck in and out), slides of background or cel layers, and multiplane parallax between layers. A "harmony" (tome-e) is a painted still standing in for animation at dramatic beats. A feet-to-face reveal is typically one tall drawing with the camera tilting up it, sometimes with a separate leg or step cycle on its own layer.

### Cited Findings
- Tsuke (stick) pan: the storyboard notes the camera following the action, with direction given. A plain "follow" tracks the action in one direction at a constant rate. A "background slide" is the physical sliding of the background to show movement. - [Scribd: Anime terms (uncertain authorship)](https://www.scribd.com/document/784390023/Anime-term-s-Organized-Terms-2)
- T.U. = Truck Up (zoom in), T.B. = Truck Back (zoom out), possibly off-centre. - [zerinespc camera-work glossary (Thai, informal)](https://zerinespc.wordpress.com/2015/11/12/camerawork/)
- Multiplane: layers at different distances from the camera create depth when the camera moves. - [Toon Boom Learn: Multiplane](https://learn.toonboom.com/modules/basic-concepts/topic/multiplane); [Wikipedia: Multiplane camera](https://en.wikipedia.org/wiki/Multiplane_camera)
- Harmony cel / tome-e / "postcard memory" (Osamu Dezaki with Akio Sugino): a cel painted over in background style (gouache, chalk-like) and held as a still. It saves drawings and marks emotional peaks (shock, sadness, turning points). Examples: Space Adventure Cobra, Aim for the Ace!, The Rose of Versailles, Black Jack. - [Animation Cel: Harmony cel](https://animation-cel.com/glossary/harmony-cel); [TV Tropes: Pastel-Chalked Freeze Frame](https://tvtropes.org/pmwiki/pmwiki.php/Main/PastelChalkedFreezeFrame); [Medium: Tome-e in anime](https://medium.com/@emiliahoarfrost/tome-e-in-anime-where-style-meets-rhythm-babdc2c2ab4f)
- Beastars draws panning backgrounds on ones while varying the character frame rate. - [animesoldier review](https://animesoldier.com/2020/06/06/why-beastars-animation-is-so-good-review/)

### Inferences
- "Feet then tilt up to face": the cheapest staging is one tall layout (feet to head) drawn as a single held image, with the camera tilting or panning up it in satsuei. If the character must be walking, only the feet or legs are animated, as a small loop on a separate layer at the bottom of the tall drawing, while the upper body holds or gets a 2 to 3 drawing bob. The tilt itself costs no drawings. No source was found that describes this exact shot; this is inferred from the pan, slide and layering practice above.
- For this channel the move maps directly to its tools: one tall ChatGPT-made image plus an animated camera tilt in the compositor, with an optional small foot loop layer.
- Harmony stills match the house rule "emotion = held frames": anime has long used a single painted still at emotional peaks as a deliberate style, not as a failure.

### Gaps
- No authoritative Japanese production glossary (e.g. from a studio or JAniCA) was fetched for PAN/T.U./T.B. notation. The two glossaries used are informal.

## 5. 3DCG for walking in modern TV anime and audience perception

### Takeaway
Studio Orange (Land of the Lustrous, Beastars) and Sanzigen build full-body movement in cel-shaded 3D on purpose and keep the frame rate low (limited-animation feel). They hand close-ups and nuance shots to 2D. Lustrous changed fan attitudes toward 3DCG; reception stays mixed where CG motion looks smooth or "floaty" against 2D backgrounds.

### Cited Findings
- Land of the Lustrous (Orange, 2017) skipped keyframe drawings and went "straight from animatics ... to 3D". All gems share the same body proportions, which let the team focus "from the neck up". - [Sakuga Blog: Kyougoku interview](https://blog.sakugabooru.com/2017/10/31/land-of-the-lustrous-director-takahiko-kyougoku-interview/)
- CG was chosen partly because translucent gems are hard to draw by hand. - [Wikipedia: Land of the Lustrous (TV)](https://en.wikipedia.org/wiki/Land_of_the_Lustrous_(TV_series))
- In Lustrous, ordinary movement was mostly CG, and 2D was used where CG could not carry nuance (most close-ups). - [PSU blog: CGI in Land of the Lustrous](https://sites.psu.edu/ayfunthingsarefun/2018/01/23/cgi-in-land-of-the-lustrous/)
- Orange's president Eiji Inomoto: their works have "a little less frames than average". A low frame rate looks gentler and a higher one harder; the trend in Japan is to make 3DCG look as close to hand-drawn as possible. Orange uses motion capture to counter "excessively static, choppily-paced" anime. - [ANN interview: Eiji Inomoto](https://www.animenewsnetwork.com/interview/2020-05-25/beastars-cg-chief-director-and-orange-president-eiji-inomoto/.159722)
- Fan reception: Lustrous is seen as having changed the community's attitude to 3DCG anime. Beastars reviews praise the boldness but criticise a sometimes-low frame rate and 3D characters that blend imperfectly with backgrounds. - [Kaori Nusantara review](https://www.kaorinusantara.or.id/english/7661/land-of-the-lustrous-anime-review-the-lustrous-hope-of-3dcg-animation); [MAL review](https://myanimelist.net/profile/xStrayWolfx/reviews); [Sakuga Blog: Beastars](https://blog.sakugabooru.com/2019/12/04/beastars-traditionally-excellent-modernity/)
- Sanzigen's business is making 3DCG look like traditional anime. - [pixivision: Sanzigen visit](https://www.pixivision.net/en/a/3122)
- Motion-capture research for anime-style motion leaves out motions and stresses speed, so the movement reads with fewer drawings. - [Keio FJ lab](https://fj.ics.keio.ac.jp/en/?p=11572)

### Inferences
- What makes 3D walking read as anime is stepped timing (holding poses on twos or threes) plus cel shading. Smooth on-ones CG motion is what audiences reject. A Blender walk rendered on threes with toon shading is the closest free equivalent of the Orange approach.
- Girls und Panzer (CG tanks, 2D girls) is the textbook split: rigid vehicles in CG, people in 2D. Not sourced in this pass.

### Gaps
- No sourced data on Berserk (2016) backlash or Girls und Panzer tank pipeline in this pass.

## 6. Person-time for one clean 8-drawing walk cycle (side, front, 3/4)

### Takeaway
I found no direct source. From the cited per-cut and per-drawing figures, a skilled animator likely needs about 1 to 3 hours for a clean 8-drawing side cycle and noticeably longer for front or 3/4. This is an estimate, not a sourced figure.

### Cited Findings
- A simple genga cut takes 1 to 2 hours; running or fighting cuts take 1 to 2 days. - [Otaku USA](https://otakuusamagazine.com/japanese-animator-two-days-work-earned-less-than-40/)
- Each drawing in a ~3,000-drawing episode takes "over an hour" (a broad claim covering key and clean-up). - [34th Street Magazine](https://www.34st.com/article/2021/10/japanese-anime-production-attack-on-titan-mappa-wit-studio-controversy-animators-freelancers-exploitative-labor-practices)
- Low in-between pay (¥200 to 400 per drawing) and 10 to 13 hour days imply many drawings per day for a douga artist. - [Sakuga Blog](https://blog.sakugabooru.com/2018/03/07/the-struggle-of-animes-novice-creators/)

### Inferences
- Side view is the easiest: the legs never overlap in depth, and the slide and pan maths is one-dimensional. Front and 3/4 walks need foreshortening, perspective scaling as the figure approaches, and correct overlap of near and far limbs, so they are usually much harder. Expect several times the side-view effort; this is unsourced practitioner consensus.
- For AI-generated frames, the bottleneck shifts from drawing time to consistency. Eight poses must keep the same character, outfit and proportions and land the planted foot in the same spot. That favours a side-view cycle on threes over a sliding background, or framing that hides the feet.

### Gaps
- No interview, book or timing log found giving hours for a walk cycle by view. The Animator's Survival Kit gives method but not person-hours. Japanese "animator assignment" posts (e.g. tekagami's 課題集) show practice walks but no time logs.
