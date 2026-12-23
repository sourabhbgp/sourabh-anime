"""finish.py: master picture + locked wav > three MP4s. Watermark place and size live here."""
import subprocess,sys
X,Y,WD,OP=296,400,190,.62; V='v4'
IN,OUT=84,650          # fades of 6 frames: never on the film part
M='build/work/master-v4.mp4'; A='audio/reel17-audio-r2.wav'; WM='../../brand/watermark/watermark.png'
tag='-colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -movflags +faststart'.split()
aud='-c:a aac -b:a 320k -ar 48000 -frames:v 684 -t 22.8'.split()
crop=sys.argv[1]
fl=f'[2]crop={crop},scale={WD}:-1:flags=lanczos,format=rgba,colorchannelmixer=aa={OP},fade=t=in:s={IN}:n=6:alpha=1,fade=t=out:s={OUT}:n=6:alpha=1[w];[0][w]overlay={X}:{Y}:format=auto,format=yuv420p,split[a][b]'
v=lambda *q:['-c:v','libx264','-preset','medium',*q,'-g','30',*tag,*aud]
p1=subprocess.Popen(['ffmpeg','-v','error','-y','-i',M,'-i',A,'-framerate','30','-loop','1','-i',WM,'-filter_complex',fl,
 '-map','[a]','-map','1:a',*v('-crf','13'),f'build/reel17-{V}.mp4',
 '-map','[b]','-map','1:a',*v('-b:v','6M','-maxrate','9M','-bufsize','12M'),f'build/reel17-{V}-post.mp4'])
p2=subprocess.Popen(['ffmpeg','-v','error','-y','-i',M,'-i',A,'-map','0:v','-map','1:a',*v('-crf','13'),f'build/reel17-{V}-nowatermark.mp4'])
sys.exit(p1.wait() or p2.wait())
