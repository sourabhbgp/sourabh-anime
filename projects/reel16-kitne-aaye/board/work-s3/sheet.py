import sys; from PIL import Image
out=sys.argv[1]; L=sys.argv[2:]; h=1300; ims=[Image.open(f).convert('RGB') for f in L]; ims=[i.resize((round(i.width*h/i.height),h),Image.LANCZOS) for i in ims]
w=Image.new('RGB',(sum(i.width+6 for i in ims),h)); x=0
for i in ims: w.paste(i,(x,0)); x+=i.width+6
w.save('/private/tmp/claude-501/s/456546152358/scratchpad/'+out)
