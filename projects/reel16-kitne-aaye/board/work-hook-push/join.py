from PIL import Image
o={k:Image.open(f'sheet-{k}.png').convert('RGB') for k in('1b','2a','2b')}
# (sheet, inner box l,t,r,b, horizontal keep 0 left..1 right, vertical keep 0 top..1 bottom)
P=[('2b',(7,7,355,681),.5,1),('1b',(350,7,739,681),1,.5),('2b',(759,7,1139,681),.5,.5),
   ('2b',(7,694,353,1366),.5,1),('2a',(368,693,742,1367),.5,.5),('2b',(759,694,1139,1366),.5,.5)]
w,h,g=450,800,12
S=Image.new('RGB',(3*w+4*g,2*h+3*g),'white')
for n,(k,(l,t,r,b),fx,fy) in enumerate(P):
    W,H=r-l,b-t
    if W*16>H*9: cw,ch=H*9//16,H
    else: cw,ch=W,W*16//9
    x=l+int((W-cw)*fx); y=t+int((H-ch)*fy)
    S.paste(o[k].crop((x,y,x+cw,y+ch)).resize((w,h),3),(g+(n%3)*(w+g),g+(n//3)*(h+g)))
import os
out='../preview/hook-push-sheet.png'; assert not os.path.exists(out); S.save(out)
S.resize((S.width//4,S.height//4),3).save('/private/tmp/claude-501/s/236910134724/scratchpad/small.png'); print(S.size)
