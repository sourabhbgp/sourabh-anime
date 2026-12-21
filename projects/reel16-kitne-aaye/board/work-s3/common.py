import json
P="projects/reel16-kitne-aaye/board/"; W=P+"work-s3/"; F=P+"frames/"; S=P+"refs/s3/"
STYLE="2D TV anime film frame, clean dark ink outlines, flat cel colour with one or two shade tones, exactly the drawing style of the reference images; no painterly texture, no grain, no blur."
NEVER="No text, no letters, no numbers, no calendar, clock, pen, pad, glass, bottle, plate, phone, cord or loose paper; no window, ceiling, fan or shelf in the picture."
HANDS="Every hand has exactly one thumb and four fingers, joined to its own arm; nothing on his wrists."
BOY="The boy is 18: spiky black hair, his RIGHT eye golden yellow (at picture left when he faces us), his LEFT eye dark brown, never swapped; one soft flat shadow under each eye; navy t-shirt with yellow collar and yellow sleeve cuffs, dark charcoal jeans, bare forearms."
def jobs(name,L):
    json.dump({"jobs":[dict(id="s3f-"+i,aspect=a,refs=r,out=W+i+".png",prompt=p) for i,a,r,p in L]},open(W+name+".json","w"),indent=1)
