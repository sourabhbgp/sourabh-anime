from PIL import Image
S='/private/tmp/claude-501/s/702078665007/scratchpad/'
def sh(out,L,b,z,cols):
    w,h=int((b[2]-b[0])*z),int((b[3]-b[1])*z); o=Image.new('RGB',(cols*(w+8),-(-len(L)//cols)*(h+8)),'white')
    for i,n in enumerate(L): o.paste(Image.open(f'film/{n}.png').crop(b).resize((w,h),Image.LANCZOS),(i%cols*(w+8),i//cols*(h+8)))
    o.save(S+out)
sh('f1.png',['S6-2-02','S6-2-03','S6-2-07','S6-2-07h','S6-2-07o','S6-2-08'],(220,260,385,490),4,3)
sh('f2.png',['S6-3-02','S6-3-07','S6-3-07h','S6-3-07o'],(130,250,380,500),3.4,2)
sh('h1.png',['S6-2-02','S6-2-04','S6-2-05','S6-2-06'],(270,450,700,970),2.2,2)
sh('h2.png',['S6-3-02','S6-3-03','S6-3-03b','S6-3-04','S6-3-05','S6-3-06'],(240,440,680,860),1.9,3)
