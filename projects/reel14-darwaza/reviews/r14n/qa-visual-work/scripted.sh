cd /Users/sourabh/Desktop/sourabh-anime
ffmpeg -hide_banner -nostats -i projects/reel14-darwaza/video/r14n/darwaza-r14n.mp4 -vf "blackdetect=d=0.1:pix_th=0.10,freezedetect=n=0.003:d=1.0" -an -f null - 2>&1 | grep -E "black_|freeze_" > projects/reel14-darwaza/reviews/r14n/qa-visual-work/black_freeze.log
python3 scripts/flicker_scan.py projects/reel14-darwaza/video/r14n/darwaza-r14n.mp4 > projects/reel14-darwaza/reviews/r14n/qa-visual-work/flicker.txt 2>&1
python3 scripts/dropout_scan.py projects/reel14-darwaza/video/r14n/darwaza-r14n.mp4 > projects/reel14-darwaza/reviews/r14n/qa-visual-work/dropout.txt 2>&1
ffmpeg -hide_banner -nostats -i projects/reel14-darwaza/video/r14n/darwaza-r14n.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -14 > projects/reel14-darwaza/reviews/r14n/qa-visual-work/loud.txt
python3 scripts/check_framing.py projects/reel14-darwaza > projects/reel14-darwaza/reviews/r14n/qa-visual-work/framing.txt 2>&1
echo done > projects/reel14-darwaza/reviews/r14n/qa-visual-work/scripted.done
