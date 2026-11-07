#!/bin/zsh
# Free WhatsApp watcher: reads the tab title only, no model. Exits (waking the session) when the in-page watcher counts a new
# message from Sourabh (title W<n>), or when the watcher is gone (page reloaded). Usage: wa_watch.sh <last_seen_n>
seen=${1:-0}
while true; do
  t=$(osascript -e 'tell application "Google Chrome" to repeat with w in windows
repeat with x in tabs of w
if URL of x contains "web.whatsapp.com" then
if title of x starts with "W" and title of x ends with " WhatsApp" then return title of x
end if
end repeat
end repeat
return "NONE"' 2>/dev/null)
  case "$t" in
    W<->" WhatsApp") n=${t#W}; n=${n% WhatsApp}; if (( n > seen )); then echo "NEW_MESSAGE n=$n"; exit 0; fi ;;
    *) miss=$((miss+1)); if (( miss >= 6 )); then echo "WATCHER_GONE title=$t"; exit 0; fi; sleep 30; continue ;;
  esac
  miss=0; sleep 30
done
