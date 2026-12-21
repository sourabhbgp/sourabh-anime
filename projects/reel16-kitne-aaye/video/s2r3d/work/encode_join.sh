# same settings and join as r3b/r3c, 3 threads. arg: frame folder
cd /Users/sourabh/Desktop/sourabh-anime/projects/reel16-kitne-aaye; O=video/s2r3d; T=$(mktemp -d)
ffmpeg -v error -n -threads 3 -framerate 30 -start_number 0 -i $1/%04d.png -frames:v 572 -vf 'scale=out_color_matrix=bt709:in_range=pc:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp' -c:v libx264 -preset slow -crf 14 -threads 3 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 $O/S2-r3d.mp4 || exit 1
printf "file '%s'\nfile '%s'\n" $PWD/video/s1r7/hook-plus-s1-r7b.mp4 $PWD/$O/S2-r3d.mp4 > $O/work/concat.txt
ffmpeg -v error -n -f concat -safe 0 -i $O/work/concat.txt -map 0:v -c copy $T/pj.mp4 && ffmpeg -v error -n -i $T/pj.mp4 -i video/s2r3b/work/join.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart $O/hook-s1-s2-r3d.mp4; echo joined
