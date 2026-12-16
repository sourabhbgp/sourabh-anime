../../../../../.venv-parler/bin/python tb.py 2>/dev/null; S=/private/tmp/claude-501/s/438157822115/scratchpad
../../../../../.venv-parler/bin/python -c "
import cv2,numpy as np
i=cv2.imread('$S/br.png'); r=lambda y,x:cv2.resize(i[y:y+220,x:x+320],(800,550),interpolation=2)
cv2.imwrite('$S/z.png',np.vstack([np.hstack([r(560,0),r(300,310),r(0,80)]),np.hstack([r(790+540,0),r(790+230,320),r(790+20,150)]),np.hstack([r(560,1280),r(300,1280+310),r(0,1280+80)]),np.hstack([r(790+540,1280),r(790+230,1280+320),r(790+20,1280+150)])]))"
