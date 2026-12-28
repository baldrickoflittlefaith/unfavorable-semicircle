"""RATE and BROTHER 16 in detail: pieces of 0.1 s every 0.05 s of one turn of RATE's loop, speed held at 1.1320, near the line. Prints where the place jumps.  python -B all_rate.py"""
from all_wave import *
a0=20.; r=run("RATE.webm","L","BROTHER 16-9I","L",a0,a0+17.6,.15,.05,1.1315,1.1326,.0005,4000,20,45); d=r[:,3]-(r[:,0]-a0)/1.1320; ok=r[:,1]>.45; print("in place",ok.sum(),"of",len(r)); last=None
for t,l,v in zip(r[ok,0],r[ok,1],d[ok]):
    if last is None or abs(v-last)>.0008: print("RATE %.2f s  offset %.4f  step %s  like %.2f"%(t,v,"" if last is None else "%+.4f"%(v-last),l))
    last=v
for i,(lo,hi) in enumerate(((1.1318,1.1323),)):
    q=run("RATE.webm","L","BROTHER 16-9I","L",21,38,.42,1.,lo,hi,.00002,4000,20,45); g=q[q[:,1]>.5]; print("speed, fine: middle %.5f, half of them within %.5f"%(np.median(g[:,2]),np.percentile(np.abs(g[:,2]-np.median(g[:,2])),50)),len(g))
for s,f in (("L","L"),("R","R"),("R","L"),("D","D")): q=run("RATE.webm",s,"BROTHER 16-9I",f,21,31,.4,1.,1.131,1.133,.0005,4000,0,60); print("RATE",s,"in BROTHER 16",f,"middle likeness %.2f"%np.median(q[:,1]))
