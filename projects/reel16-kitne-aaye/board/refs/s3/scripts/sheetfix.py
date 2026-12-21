from PIL import Image; import numpy as np,sys
a=np.asarray(Image.open(sys.argv[1]).convert('RGB')).copy()   # keep the 51/100 zone empty: no ink right of 27 % of the sheet, top third
a[126:575,338:380]=a[126:575,430:472]; Image.fromarray(a).save(sys.argv[2])
