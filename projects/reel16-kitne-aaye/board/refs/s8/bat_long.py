"""sisB-t2 -> sisB-long: the film's bat has a longer handle (38 % of the bat, bat-src). Three more navy wraps (75 px), the plain wood 75 px shorter; toe, hands, girl unchanged."""
from PIL import Image
a=Image.open('sisB-t2.png').convert('RGB'); o=a.copy(); D=75; X0,X1=178,336
bg=a.crop((20,690,178,800)); o.paste(bg,(X0,690))
o.paste(a.crop((X0,704,X1,765)),(X0,704+D))                                   # shoulders of the blade
o.paste(a.crop((X0,765,X1,1330)).resize((X1-X0,565-D),3),(X0,765+D))          # plain wood
o.paste(a.crop((222,604,292,706)),(222,604+D))                                # handle, moved down over its own wraps
o.save('sisB-long.png'); o.crop((150,330,420,900)).resize((810,1710),3).save('m.png')
