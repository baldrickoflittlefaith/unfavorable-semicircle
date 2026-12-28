"""usage: breadth.py reduce (reads the video, writes breadth-input.npz); breadth.py test (reads only that file and tools/repeat/breadth_mesh.txt)
R7. BREADTH: the first 3,053 rings, which no fit used. Only the largest and the smallest number of each frame count. Own code; Blender's generator from its published source."""
import subprocess,glob,re,numpy as np,bisect,os
S='scratch/'
import sys
IN='analysis/refute/breadth-input.npz'
if sys.argv[1]=='reduce':
    src=open(glob.glob(S+'bsrc/v2.77a-noise.c')[0]).read(); hsh=[int(v,16) for v in re.search(r'hash\[512\] = \{(.*?)\}',src,re.S).group(1).replace('\n',' ').split(',') if v.strip()]
    # the video: only the first 262,000 frames
    f=glob.glob('archive-org/unfavorablesemicircle_201912/youtube2/*BREADTH 0*.webm')[0]; n=262000
    p=subprocess.Popen(["ffmpeg","-nostdin","-v","error","-threads","1","-i",f,"-frames:v",str(n),"-pix_fmt","rgb24","-f","rawvideo","-"],stdout=subprocess.PIPE); V=[]
    while b:=p.stdout.read(7500*2000): V.append(np.median(np.frombuffer(b,np.uint8).reshape(-1,2500,3),1))
    V=np.concatenate(V); print('frames',len(V))
    np.savez(IN,V=V.astype(np.uint8),h=hsh); sys.exit()
V=np.load(IN)['V'].astype(float); hsh=np.load(IN)['h'].tolist()
class R:
    def seed(s,v): s.X=((v&0xffffffff)<<16)|0x330E
    def step(s): s.X=(0x5DEECE66D*s.X+0xB)&((1<<48)-1); return s.X>>17
    def __init__(s,v):
        s.seed(v+hsh[v&255]); 
        for _ in range(2): v=s.step(); s.seed(v+hsh[v&255])
def rnd(seed,n): r=R(seed); return np.array([r.step() for _ in range(n)])/2147483648.
u=rnd(1,386); o=np.sort(u); print('step 2, seed 1: numbers under 0.5:',(u<.5).sum(),'| corner 113 has',round(u[113],4),'| corners between 0.5 and it:',((u>=.5)&(u<u[113])).sum())
e=(102*np.arange(len(V))+414)//90-6; ok=(e>=0)&(e<3053*96); V=V[ok]; e=e[ok]; ring=e//96; pos=e%96; hi=V.max(1); lo=V.min(1)
face=pos//6; c=np.array([0,1,2,2,3,0])[pos%6]; end=np.array([0,1,1,0])[c]; ang=2*np.pi*(face+np.array([0,0,1,1])[c])/16
rows=[l.split() for l in open('tools/repeat/breadth_mesh.txt') if l[0] in 've']; v0=np.array([r[1:] for r in rows if r[0]=='v'],float); e0=np.array([r[1:] for r in rows if r[0]=='e'],int)
def screw(v,ed,ax):          # Blender's order: turned corners step by step; old edges, edges along the turn, turned edges
    k=len(v); i,j=((1,2),(2,0),(0,1))[ax]; o=[]
    for s in range(16): t=2*np.pi*s/16; q=v.copy(); q[:,i]=np.cos(t)*v[:,i]-np.sin(t)*v[:,j]; q[:,j]=np.sin(t)*v[:,i]+np.cos(t)*v[:,j]; o.append(q)
    a=np.arange(16*k); return np.concatenate(o),np.concatenate([ed,np.stack([a,(a+k)%(16*k)],1),np.concatenate([ed[:,None]+k*np.arange(1,16)[None,:,None]]).reshape(-1,2)])
v2,e2=screw(*screw(v0,e0,2),1)
REG=[(-1.6526,8.5922,-10.3576,95),(-95,95,2.6739,4.9846),(38.2726,47.693,-78,78),(-95,95,-22.6,-21.8)]
def made(s6,s7,factor=.5657,reg=REG):
    v=v2.copy(); keep=rnd(s6,len(v))>=.5; left=np.flatnonzero(keep); ch=left[rnd(s7,len(left))<.5]; m=v[ch].mean(0); v[ch]=m+(v[ch]-m)*factor; v=v*20.99
    for a,b,cc,d in reg: keep&=~((v[:,0]>a)&(v[:,0]<b)&(v[:,1]>cc)&(v[:,1]<d))
    return v[e2[keep[e2].all(1)]]
idx=np.argsort(ring,kind='stable'); st=np.searchsorted(ring[idx],np.arange(3054))
def path(name,E,width=200,limit=2.0,offset=0):
    run=[]; cand=0
    for i in range(3053):
        k=idx[st[i]:st[i+1]]; j0=max(0,i-width+offset); Q=E[j0:i+width+offset]; best=np.full(len(Q),99.)
        for fl in (0,1):
            for sg in (1,):
                q=Q[:,(end[k]^fl)]; x=np.cos(ang[k])*q[...,0]-np.sin(ang[k])*q[...,1]+111.2; y=np.sin(ang[k])*q[...,0]+np.cos(ang[k])*q[...,1]+107.; z=q[...,2]+109.
                w=np.stack([x,y,z],-1); best=np.minimum(best,.5*(np.abs(w.max(-1)-hi[k]).mean(1)+np.abs(w.min(-1)-lo[k]).mean(1)))
        g=np.flatnonzero(best<limit); cand+=len(g)>0
        for j in (g+j0)[::-1]: b=bisect.bisect_left(run,j); run[b:b+1]=[j]
    print(f"{name:44s} edges {len(E):6d} | rings on one rising path {len(run)/3053:.1%} | rings near any of the {2*width} edges about it {cand/3053:.1%}",flush=True)
full=made(2,4); path('seeds 2, 4, all settings',full)
path('seeds 3, 4',made(3,4)); path('seeds 2, 5',made(2,5)); path('seeds 2, 4, order shuffled',full[np.random.default_rng(0).permutation(len(full))])
path('seeds 2, 4, NO regions, factor 0.5',made(2,4,.5,[]),1500); path('seeds 3, 4, NO regions, factor 0.5',made(3,4,.5,[]),1500); path('seeds 2, 5, NO regions, factor 0.5',made(2,5,.5,[]),1500)
