import json
from PIL import Image
P='projects/100k-thank-you/'; A=P+'anim/'
g=Image.open(A+'S1-02/raw/guide.png').convert('RGB')
J=[]
for i in range(1,8):
    c=g.crop((i%4*418,(i//4)*470+1,(i%4+1)*418,(i//4+1)*470-2)).resize((941,1058),Image.LANCZOS); c.save(A+f'S1-02/g{i+1}.png')
    J.append(dict(id=f'S1-02-w{i+1}',out=f'{A}S1-02/raw/w{i+1}.png',refs=[A+'S1-02/raw/green.png',A+f'S1-02/g{i+1}.png'],aspect='9:16',prompt="Edit image 1 in place. Same camera, same size, same position to the pixel, same ink outline and flat cel colours, same flat pure green (#00FF00) background. Image 2 is a small rough guide of the same man for the WIND only. Change ONLY the hair and the open front of his denim jacket so they match image 2: the outer hair locks and tips bend and stream toward the picture right by the same amount as in image 2, and the collar points and the two open front edges of the jacket lift and flutter by the same amount as in image 2, all the way down to the bottom of the picture; where a jacket front lifts we see more plain navy t-shirt. The hair stays BLACK like image 1, with only the same thin warm rim of light on its right edge, no brown patches. His head, face, both eyes (the gold one on picture left uncovered), brows, closed mouth, ears, neck, yellow collar, shoulders, pockets and sleeves stay exactly as in image 1. No text, no border."))
json.dump({"jobs":J},open(A+'jobs-mine4.json','w'),indent=1)
