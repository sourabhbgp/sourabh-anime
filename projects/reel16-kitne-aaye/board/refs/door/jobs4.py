import json,re,sys
exec(open('jobs2.py').read().split("N={")[0])
SAME=SAME.replace("Edit image 1. This is the next drawing of the same locked shot:","This is the next drawing of the locked shot in the reference picture:")
def jobs(N,out):
    J=[dict(id=f'door-{k}-t{i}',out=D+f'{k}-t{i}.png',aspect='1:1',refs=[D+'s1-t2.png'],prompt=SAME+T[k]) for k,i in N]
    json.dump({'board':P[:-1],'jobs':J},open(out,'w'),indent=1)
if __name__=='__main__': jobs([('s0',1),('s0',2),('s2',2),('s6',1),('s6',2),('s7',1)],'jobs/j4.json')
