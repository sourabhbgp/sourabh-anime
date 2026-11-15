# Studio

A small local web app that shows a storyboard live while agents draw it, and takes Sourabh's verdicts.
Spec: `docs/plans/studio-plan.md`. The rules agents follow: `CONTRACT.md`.

## Start

```
npm --prefix studio install --prefer-offline   # first time only
npm --prefix studio start                      # http://127.0.0.1:4747
```

`start` builds the page if there is no build (or the page source is newer), then one Node process serves the
page, the API, the live event stream and the pictures. `npm --prefix studio run dev` runs Vite on 4748 only
while the page itself is being changed. `npm --prefix studio run check` fails on an em-dash, emoji or
exclamation mark in Studio text.

Environment (tests use these): `STUDIO_PORT` (4747), `STUDIO_STATE` (`studio/.state/`, which boards are added),
`STUDIO_CACHE` (`studio/.cache/`, thumbnails).
