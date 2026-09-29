#!/bin/zsh
# Scaffold a reel project.
# Usage: .claude/skills/reel/scripts/new_reel.sh <campaign>-<slug>   e.g. everyday-ai-fridge-dinner
# Creates projects/<name>/ with the folder layout, a HyperFrames project in video/, and this
# skill's current design system and scene harness copied in. Copied, not linked: a posted reel
# must rebuild exactly as it shipped even after the templates improve.
set -e
name=$1; [ -z "$name" ] && { echo "usage: new_reel.sh <name>"; exit 1; }
root=${0:A:h:h:h:h:h}
skill=${0:A:h:h}
p=$root/projects/$name
[ -e $p/video ] && { echo "$p/video already exists"; exit 1; }
mkdir -p $p/media/runs $p/media/art $p/media/voice $p/out $p/cover
cd $p
HYPERFRAMES_SKIP_SKILLS=1 npx --yes hyperframes@0.8.78 init video --non-interactive --example blank >/dev/null
rm -f video/CLAUDE.md video/AGENTS.md video/index.html
mkdir -p video/compositions video/specs video/assets/data
cp -R $skill/templates/video/. video/
cat > narration.json <<JSON
{
  "title": "$name",
  "engine": "elevenlabs-dialogue",
  "voiceNote": "Cast brand/voice/cast.json, Eleven v3 Text to Dialogue: scripts/eleven_dialogue.py then scripts/split_take.py",
  "size": [1080, 1920],
  "burnCaptions": false,
  "captionFont": "'Baloo 2'",
  "fonts": [
    {"family": "Baloo 2", "src": "assets/fonts/baloo2-devanagari-800.woff2", "weight": 800},
    {"family": "Baloo 2", "src": "assets/fonts/baloo2-latin-800.woff2", "weight": 800},
    {"family": "Baloo 2", "src": "assets/fonts/baloo2-devanagari-600.woff2", "weight": 600},
    {"family": "Baloo 2", "src": "assets/fonts/baloo2-latin-600.woff2", "weight": 600}
  ],
  "beats": []
}
JSON
cat > facts.md <<MD
# Facts: $name

Every prompt, answer and claim on screen or in the voice, with where it came from.
AI output shown on screen is from a real run, saved in media/runs/.

| Claim or on-screen content | Value | Source |
|---|---|---|
MD
echo "scaffolded $p"
