from comp import *
from regf import register
pb=load(B+'S3-07b.png')[:1672]
rb,best=register(pb,'edit-c1.png'); print('b',best)
Image.fromarray(rb.astype('uint8')).save('c1-reg-b.png')
pc_=load(B+'S3-07c.png')[:1672]
for k in ('k1','k2'):
    rk,best=register(pc_,f'edit-{k}.png'); print(k,best)
    Image.fromarray(rk.astype('uint8')).save(f'{k}-reg.png')
