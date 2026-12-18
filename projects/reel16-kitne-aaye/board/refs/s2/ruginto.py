# rug band behind and left of the table: from try 3, moved to the far edge of the table of try 2 (colour fixed). Nothing else changes.
import numpy as np, cv2
a=cv2.imread('hall-left-col.png'); b=cv2.imread('hall-left-try3.png')
M=np.float32([[1,0,-15],[0,1,-27]]); s=cv2.warpAffine(b,M,(a.shape[1],a.shape[0]),borderMode=cv2.BORDER_REPLICATE)
m=np.zeros(a.shape[:2],np.uint8)
cv2.fillPoly(m,[np.array([(0,984),(429,984),(435,992),(479,1054),(500,1084),(467,1084),(438,1027),(61,1027),(0,1131)])],255)
m[:1008,418:444]=0; m[:1019,443:457]=0; m[:1049,456:481]=0  # the side table's legs stay, in front of the rug
k=(cv2.GaussianBlur(m,(0,0),.7)/255.)[...,None]
o=(a*(1-k)+s*k).round().astype(np.uint8); cv2.imwrite('S2-hall-left.png',o)
z=lambda i:cv2.resize(i[900:1250,0:620],None,fx=1.6,fy=1.6)
cv2.imwrite('/private/tmp/claude-501/s/562721319548/scratchpad/rug.png',np.vstack([z(a),z(o)]))
