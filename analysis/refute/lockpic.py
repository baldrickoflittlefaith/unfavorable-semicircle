"""R4. LOCK posted in June 2022: quarter turn among pixels that no frame shows; and in what the copy has beyond the video."""
import subprocess,glob,numpy as np
from PIL import Image
from scipy.ndimage import uniform_filter
V=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",glob.glob("one-offs/first-channel/*LOCK-P5V*.mkv")[0],"-an","-fps_mode","passthrough","-pix_fmt","rgb24","-f","rawvideo","-"],stdout=subprocess.PIPE).stdout,np.uint8)
side=int(round((len(V)/49342/3)**.5)); V=V.reshape(-1,side*side,3); print('frames',len(V),'side',side)
V=np.stack([np.median(V[i:i+2000],1) for i in range(0,len(V),2000)][:0] or [np.median(f,0) for f in V])
C=np.asarray(Image.open("sources/community-wiki/docs/june_22_LOCK_version.png").convert("RGB")).astype(float); print('copy',C.shape)
k=(38*np.arange(len(V))+11)//30; seen=np.zeros(62500,bool); seen[k]=True; print('unseen',(~seen).sum()); seen=seen.reshape(250,250)
r=lambda a,b:np.corrcoef(a,b)[0,1]
def report(name,Z,masks):
    for cn,z in (('R-G',Z[...,0]-Z[...,1]),('G-B',Z[...,1]-Z[...,2]),('sum',Z.sum(2))):
        z=z-(uniform_filter(z,7)*49-z)/48; q=np.rot90(z); out=[]
        for mn,m in masks(seen).items():
            v=r(z[m],q[m]); w=[r(z[a],b[a]) for i in range(-12,13) for j in range(-12,13) if abs(i)+abs(j)>1 for b in [np.roll(q,(i,j),(0,1))] for a in [masks2(mn,i,j)]]
            out.append(f"{mn}: {v:.3f} (n {m.sum()}, spread at {len(w)} other moves {np.std(w):.3f}, highest {max(w):.3f})")
        print(' ',name,cn,' | '.join(out))
def masks(s):
    t=np.rot90(s); return {'both seen':s&t,'both unseen':~s&~t,'one of each':s^t}
def masks2(n,i,j):
    t=np.roll(np.rot90(seen),(i,j),(0,1)); return {'both seen':seen&t,'both unseen':~seen&~t,'one of each':seen^t}[n]
report('copy 2022',C,masks)
# seen pixels: copy minus video's colour
D=np.zeros((62500,3)); D[k]=C.reshape(-1,3)[k]-V; D=D.reshape(250,250,3)
print(' copy less video at seen pixels: spread',D[seen].std(0).round(2),' at most',np.abs(D[seen]).max(0))
z=D.copy(); q=np.rot90
for cn,f in (('R-G',D[...,0]-D[...,1]),('G-B',D[...,1]-D[...,2]),('sum',D.sum(2))):
    m=seen&q(seen)&(C.max(2)>20)&(q(C.max(2))>20); w=[r(f[a],b[a]) for i in range(-12,13) for j in range(-12,13) if abs(i)+abs(j)>1 for b in [np.roll(q(f),(i,j),(0,1))] for a in [seen&np.roll(q(seen),(i,j),(0,1))&(C.max(2)>20)&(np.roll(q(C.max(2)),(i,j),(0,1))>20)]]
    print('  remainder, lit pixels',cn,f"{r(f[m],q(f)[m]):.3f} n {m.sum()} spread {np.std(w):.3f} highest {max(w):.3f}")
