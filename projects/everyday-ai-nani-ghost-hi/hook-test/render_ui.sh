#!/bin/bash
# Renders the reel-card UI (card2-ui: the wide card), icons and text cards (Baloo 2 800 via @font-face) to transparent PNGs
# in media/art/hook/cut/. Run: projects/everyday-ai-nani-ghost-hi/hook-test/render_ui.sh
set -e
D="$(cd "$(dirname "$0")" && pwd)"
OUT="$D/../media/art/hook/cut"
mkdir -p "$OUT"
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
shot() {
  "$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=1 \
    --default-background-color=00000000 --window-size=1080,1920 --virtual-time-budget=3000 \
    --screenshot="$OUT/$1.png" "$2" 2>/dev/null
}
shot text-din "file://$D/ui/text.html#3%20din%20pehle..."
shot text-verA "file://$D/ui/text.html#Version%20A%3A%0Aaa%20jao"
shot text-verB "file://$D/ui/text.html#Version%20B%3A%0Ais%20Diwali%20aa%20jaun%3F"
shot post-ui "file://$D/ui/post-ui.html"
echo done
