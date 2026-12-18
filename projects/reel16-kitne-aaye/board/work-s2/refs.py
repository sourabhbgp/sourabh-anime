from PIL import Image
F='../frames/'
g=lambda n,b:Image.open(F+n+'.png').convert('RGB').crop(b)
def row(parts,h,out):
    ps=[p.resize((int(p.width*h/p.height),h),Image.LANCZOS) for p in parts]
    im=Image.new('RGB',(sum(p.width for p in ps)+20*(len(ps)-1),h),(223,214,214)); x=0
    for p in ps: im.paste(p,(x,0)); x+=p.width+20
    im.save(out); print(out,im.size)
# boy kneeling + head, sister heads only (no bat), cup
row([g('S1-lead',(310,200,800,890)),g('S1-lead',(752,90,1200,785)),g('S1-sister-evening',(820,170,1215,845)),g('S1-sister-evening',(1262,170,1652,845)),g('S2-cup',(540,280,1060,690))],700,'ref-kids-cup.png')
row([g('S2-papa-kurta',(0,0,560,941)),g('S1-papa-evening',(687,90,1174,843))],900,'ref-papa.png')
row([g('S1-mummy-evening',(950,0,1672,911)),g('S2-mummy-chai',(755,180,1205,822))],900,'ref-mummy.png')
row([g('S1-lead',(752,90,1200,785)),g('S1-lead',(1217,90,1665,785))],1100,'ref-boy.png')
