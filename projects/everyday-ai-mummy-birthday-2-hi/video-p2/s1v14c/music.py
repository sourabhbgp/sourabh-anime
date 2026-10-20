# S1 v14 music: NONE (Sourabh's plan: no music anywhere in the hook). Writes a silent video-p2/s1v14/music.wav of the scene
# length so mix.sh and sound-v3/build.py (S1DIR/music.wav) see the same stem layout as s1v13.
import json, wave
W = "video-p2/s1v14c"; SR = 48000; DUR = json.load(open(f"{W}/times.json"))["DUR"]
with wave.open(f"{W}/music.wav", "wb") as o:
    o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes(b"\0" * 4 * int(round(DUR * SR)))
print(f"music.wav: silence, {DUR} s")
