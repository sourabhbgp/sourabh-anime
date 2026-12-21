"""python jobs_next.py book <open.png> | fig5 <head.png> : writes the next job files"""
import json,sys
R="projects/reel16-kitne-aaye/board/refs/s3/"
if sys.argv[1]=="book":
    B=("Edit image 1, a 2D anime prop drawing of an open green hard-cover textbook lying flat, seen by its reader from steeply above, on a flat magenta background. Same drawing style, ink line weight, colours, light and view; the spine fold stays exactly vertical at the middle of the picture. The LEFT half of the book stays exactly where it is, same size, same outline. ")
    E=" Plain flat pure magenta background (#FF00FF), no shadow on the background, no hands, no text, no title, no paper sheet."
    J=[("book-half-t1",B+"CHANGE: the RIGHT half (its pages together with the back cover) is being closed: it is lifted on the spine fold like a door and stands up steeply, leaning over a little toward the left half. From above it is now a narrow tall shape directly beside the spine fold, about one third as wide as the left page, and we see mostly the outside of its plain dark olive green back cover, the cream page edges along its top and bottom rim. Right of it only magenta, where the right half lay before. The left page with its lines is still visible."),
       ("book-shut-t1",B+"CHANGE: the RIGHT half has been folded over completely onto the left half: the book is SHUT. Only one closed book is left, lying exactly where the LEFT half was, with exactly the left half's outline and size: tall and narrow, its plain dark olive green back cover facing up and filling it, the rounded spine at its right side along the old fold line, a thin rim of cream page edges showing along the left side and the bottom. The cover is plain: no title, no picture, no label. The whole right half of the picture is empty magenta.")]
    json.dump({"jobs":[{"id":"s3-"+i,"aspect":"1:1","out":R+i+".png","refs":[sys.argv[2]],"prompt":p+E} for i,p in J]},open(R+"jobs/c3.json","w"),indent=1)
else:
    j=json.load(open(R+"jobs/a3.json"))["jobs"][2]; j["refs"][0]=sys.argv[2]
    json.dump({"jobs":[j]},open(R+"jobs/a6.json","w"),indent=1)
