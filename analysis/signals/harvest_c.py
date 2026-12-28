#!/usr/bin/env python3
"""HARVEST's 13 spoken Cs against its picture and sound. python3 -I harvest_c.py harvest.rgb HARVEST_4k.s16 OUT.png
Picture: one pixel per frame, 15/s, 750 wide. Sound: 0.5 s frames, 16 log bands. Compared with 20,000 random sets of 13 times and with the same spacing shifted round the clock."""
import sys,numpy as np
from PIL import Image,ImageDraw
T=np.array([416.89,738.27,1024.67,2108.17,4128.66,12075.56,15605.84,17072.6,22414.37,22832.21,23137.91,23584.70,23932.0])
v=np.fromfile(sys.argv[1],np.uint8).reshape(-1,3).astype(float); x=np.memmap(sys.argv[2],np.int16,"r"); rng=np.random.default_rng(1)
n=2000; m=len(x)//n; E=np.zeros((m,16)); ed=np.round(np.geomspace(60,1950,17)/2).astype(int)
for s in range(0,m,4000):
    a=np.asarray(x[s*n:min(m,s+4000)*n],float).reshape(-1,n)/32768; F=np.abs(np.fft.rfft(a*np.hanning(n)))**2; E[s:s+len(a)]=np.stack([F[:,p:q].sum(1) for p,q in zip(ed[:-1],ed[1:])],1)
E=10*np.log10(E+1e-6); lv=10*np.log10((10**(E/10)).sum(1)); K=np.cumsum(np.vstack([np.zeros(16),E]),0)
def jump(w,g=2):  # mean of w frames after minus before, leaving g frames round the letter
    i=np.arange(m); a=np.clip(i+g+1,0,m-w-1); b=np.clip(i-g-w,0,m-w-1); return np.sqrt((((K[a+w]-K[a])-(K[b+w]-K[b]))**2).mean(1))/w
c=np.cumsum(np.vstack([np.zeros(3),v]),0); N=len(v)
def pj(w): i=np.arange(N); a=np.clip(i+1,0,N-w-1); b=np.clip(i-w,0,N-w-1); return np.abs((c[a+w]-c[a])-(c[b+w]-c[b])).sum(1)/w
up=np.abs(v-np.roll(v,750,0)).sum(1)
S={"sound level":(lv,2),"sound change 5 s":(jump(10),2),"sound change 30 s":(jump(60),2),"sound change 3 min":(jump(360),2),"pixel brightness":(v.sum(1),15),"pixel colour spread":(v.max(1)-v.min(1),15),"pixel change 1 frame":(pj(1),15),"picture change 1 s":(pj(15),15),"picture change 10 s":(pj(150),15),"differs from pixel above":(up,15)}
U=len(v)/15
for k,(f,r) in S.items():
    sf=np.sort(f); rkf=lambda z:np.searchsorted(sf,z)/len(sf)
    g=np.array([f[min(len(f)-1,int(t*r))] for t in T]); rk=rkf(g); a=rk.mean(); q=f[(rng.random((20000,13))*len(f)).astype(int)]; rs=rkf(q); sh=np.array([np.mean(rkf(f[((T+o)%U*r).astype(int).clip(0,len(f)-1)])) for o in rng.random(2000)*U])
    print("%-26s mean rank %.2f  p(random) %.3f  p(shifted) %.3f  ranks"%(k,a,2*min((rs.mean(1)>=a).mean(),(rs.mean(1)<=a).mean()),2*min((sh>=a).mean(),(sh<=a).mean())),rk.round(2).tolist())
fr=(T*15).astype(int); print("row,col at 750 wide",[(int(f//750),int(f%750)) for f in fr]); 
def ray(z): return abs(np.exp(2j*np.pi*z).mean())
R=[(ray(fr%w/w),w) for w in (50,100,150,250,375,500,700,750,1500)]; print("lining up in columns (1 = all, random ~0.25)",[(w,round(r,2)) for r,w in R]); print("gaps s",np.diff(T).round(1).tolist())
im=Image.fromarray(v[:len(v)//750*750].astype(np.uint8).reshape(-1,750,3)).resize((1500,len(v)//750*2),0); d=ImageDraw.Draw(im)
for f in fr: y,z=f//750*2,f%750*2; d.ellipse((z-9,y-9,z+9,y+9),outline="yellow",width=3)
W=1500; h=130; o=Image.new("RGB",(W,im.height+h),"white"); o.paste(im,(0,0)); d=ImageDraw.Draw(o)
for i in range(W):
    q=lv[i*m//W:(i+1)*m//W]; s=lambda z:im.height+h-5-(np.clip(z,-60,60)+60); d.line((i,s(q.min()),i,s(q.max())),fill="gray")
for t in T: d.line((t/U*W,im.height,t/U*W,im.height+h),fill="red")
o.save(sys.argv[3]); print("level range",np.percentile(lv,[0,5,50,95,100]).round(1))
