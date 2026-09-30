# Lip flap (talking mouths) for this reel

Every TALKING shot overlays four mouth drawings on the panel and swaps them frame by frame from the
voice loudness (anime style: closed smile, slightly open, open, wide). Approved by Sourabh on the lab test
(`lab/lip-flap/`). Only the speaking character's mouth moves; in non-talking uses of a talking panel
show mouth0 (the closed mouth, identical to the panel) or no overlay at all.

## Markup: inside the SAME `.cam` element as the panel `<img>` (so push-ins move both)

The panel img is `object-fit: cover` in a 1080x1920 cam; the positions below are already in that cam space.

| Panel | Panel px | left | top | size (px, square) |
|---|---|---|---|---|
| p03 | 1440x2598 | 372.8 | 276.0 | 420.0 |
| p04 | 1440x2554 | 372.0 | 789.8 | 375.0 |
| p05 | 1440x2560 | 381.8 | 686.2 | 405.0 |
| p06 | 1440x2603 | 385.5 | 268.9 | 420.0 |
| p08 | 1440x2606 | 564.0 | 359.2 | 405.0 |
| p12 | 1440x2552 | 368.2 | 540.0 | 405.0 |
| p13 | 1440x2609 | 489.8 | 193.9 | 375.0 |
| p13b | 1440x2576 | 422.2 | 211.5 | 375.0 |
| p15 | 1440x2592 | 257.2 | 499.5 | 450.0 |

```html
<img class="mouth" id="<scene>-m0" src="assets/img/mouths/<panel>/mouth0.png" style="position:absolute; left:<left>px; top:<top>px; width:<size>px; height:<size>px; opacity:1" alt="" />
<!-- same for m1, m2, m3 with opacity:0 -->
```

Do NOT give `.mouth` the `.cam img` rule (`inset:0; width:100%`): override with the inline style above,
or scope the panel rule to `.cam img.panel`.

## Timeline: paste between these markers (sub-compositions cannot load local scripts)

```js
/* BEGIN lipflap */
function lipflap(tl, ids, states, t0) {  // ids: [m0,m1,m2,m3] element ids; t0: scene time the line starts
  const el = ids.map((i) => document.querySelector('[id="' + i + '"]'));
  el.forEach((e, k) => gsap.set(e, { opacity: k === 0 ? 1 : 0 }));
  let prev = 0;
  states.forEach((s, f) => {
    if (s === prev) return;
    el.forEach((e, k) => tl.set(e, { opacity: k === s ? 1 : 0 }, t0 + f / 30));
    prev = s;
  });
  el.forEach((e, k) => tl.set(e, { opacity: k === 0 ? 1 : 0 }, t0 + states.length / 30));  // rest after
}
/* END lipflap */
```

States are per frame (30 fps) from the start of the BEAT's audio (the beat wav, which already includes its
lead-in): the scene starts at its beat start, so t0 = 0 for the line spoken in that scene. Paste the array
for your beat inline (from below). Cut to a different talking panel mid-line: call lipflap for each shot
with the slice of states for that shot and its own t0.

## States per beat (0 closed, 1 slightly open, 2 open, 3 wide)

- `02-rule`: `[0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 3, 3, 0, 0, 0, 0, 2, 2, 3, 3, 0, 0, 2, 2, 3, 3, 1, 1, 2, 2, 3, 3, 3, 3, 2, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 3, 3, 0, 0, 3, 3, 3, 3, 1, 1, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 1, 1, 3, 3, 3, 3, 1, 1, 1, 1, 3, 3, 1, 1, 0, 0, 3, 3, 2, 2, 2, 2, 3, 3, 1, 1, 3, 3, 1, 1, 3, 3, 3, 3, 0, 0, 1, 1, 3, 3, 3, 3, 1, 1, 3, 3, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 1, 1, 3, 3, 3, 3, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]`
- `03-kuch-bhi`: `[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 3, 3, 0, 0, 2, 2, 2, 2, 1, 1, 2, 2, 3, 3, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]`
- `04-nahi`: `[0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 3, 3, 0, 0, 2, 2, 3, 3, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 1, 1, 1, 1, 2, 2, 3, 3, 2, 2, 3, 3, 1, 1, 2, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]`
- `05-kitchen`: `[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 0, 0, 2, 2, 3, 3, 1, 1, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 2, 2, 3, 3, 1, 1, 3, 3, 1, 1, 0, 0, 2, 2, 3, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]`
- `06-bachao`: `[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 3, 3, 2, 2, 2, 2, 1, 1, 2, 2, 0, 0, 2, 2, 2, 2, 0, 0, 2, 2, 2, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 1, 1, 2, 2, 3, 3, 1, 1, 3, 3, 2, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]`
- `07-prompt`: `[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 0, 0, 1, 1, 3, 3, 2, 2, 3, 3, 1, 1, 3, 3, 3, 3, 3, 3, 3, 3, 1, 1, 3, 3, 2, 2, 1, 1, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 3, 3, 1, 1, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 3, 3, 2, 2, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]`
- `11-hotel`: `[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 1, 1, 2, 2, 3, 3, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 2, 2, 0, 0, 3, 3, 3, 3, 2, 2, 3, 3, 1, 1, 0, 0, 3, 3, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 2, 2, 0, 0, 2, 2, 3, 3, 1, 1, 2, 2, 3, 3, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]`
- `12-kal`: `[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 2, 2, 1, 1, 2, 2, 3, 3, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]`
- `13-mummy-kuch`: `[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 2, 2, 1, 1, 1, 1, 3, 3, 3, 3, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]`
- `14-aapka`: `[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 3, 3, 1, 1, 1, 1, 0, 0, 0, 0, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 3, 3, 2, 2, 1, 1, 3, 3, 2, 2, 3, 3, 3, 3, 0, 0, 1, 1, 3, 3, 2, 2, 2, 2, 2, 2, 1, 1, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]`
- `15-mummy-bachao`: `[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 2, 2, 1, 1, 0, 0, 3, 3, 0, 0, 3, 3, 1, 1, 3, 3, 2, 2, 2, 2, 2, 2, 1, 1, 3, 3, 3, 3, 3, 3, 2, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]`
