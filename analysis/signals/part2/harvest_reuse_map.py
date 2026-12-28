#!/usr/bin/env python3
"""Sort HARVEST's repeats into blocks. python3 -I harvest_reuse_map.py harvest_reuse.tsv OUT.png   A block = neighbouring samples whose copies lie at the same distance (within 0.05 s), r >= 0.7, sharp peak."""
import sys,numpy as np; from PIL import Image,ImageDraw
a=np.loadtxt(sys.argv[1],skiprows=1); g=(a[:,1]>=.7)&(a[:,3]<.8); print(len(a),"loud samples;",g.sum(),"copied (%.0f %%)"%(100*g.mean())); d=a[:,2]-a[:,0]; B=[]
for i in np.flatnonzero(g):
    if B and abs(d[i]-B[-1][2])<.05 and a[i,0]-B[-1][1]<=95: B[-1][1]=a[i,0]; B[-1][3]+=1; B[-1][4].append(a[i,1])
    else: B.append([a[i,0],a[i,0],d[i],1,[a[i,1]]])
print("blocks of two or more samples:",sum(b[3]>1 for b in B),"holding",sum(b[3] for b in B if b[3]>1),"samples; single samples",sum(b[3]==1 for b in B))
for b in B:
    if b[3]>1: print("%8.1f to %8.1f s is the same as %8.1f to %8.1f s  distance %+10.2f s, %d samples, r %.2f"%(b[0],b[1],b[0]+b[2],b[1]+b[2],b[2],b[3],np.median(b[4])))
S=900; im=Image.new("RGB",(S+60,S+40),"white"); q=ImageDraw.Draw(im); q.rectangle((50,10,50+S,10+S),outline="gray")
for i in np.flatnonzero(g): x,y=50+S*a[i,0]/35000,10+S-S*a[i,2]/35000; q.rectangle((x-1,y-1,x+1,y+1),fill="black")
for h in range(0,10): q.text((50+S*h*3600/35000,S+14),"%dh"%h,fill="blue"); q.text((4,4+S-S*h*3600/35000),"%dh"%h,fill="blue")
im.save(sys.argv[2])
