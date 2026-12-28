"""A and B of CHECKS.txt: exact row lengths, and the order of the colours in time.
  ffmpeg -i one-offs/first-channel/*LOCK-P5* -map 0:a -f f32le LOCK.f32
  python3 -I -B analysis/lock-icons/bytes.py LOCK.f32 > analysis/lock-icons/bytes.txt"""
import numpy as np, sys
from PIL import Image
R=48000; x=np.fromfile(sys.argv[1],"<f4").reshape(-1,2)[:,0].astype(float)
def spec(y,P):
    # power of the whole-row repeat: sum over many rows, scanning P finely by the likeness k rows apart
    i=np.arange(len(y)); t=np.arange(0,len(y)-4*P-2,5.); a=np.interp(t,i,y); return np.mean([np.corrcoef(a,np.interp(t+k*P,i,y))[0,1] for k in (1,2,3,4)])
print("A. row length on steps of 0.25 samples, comparing rows 1 to 4 apart")
got={}
for n,a,b,g,w,c in (("star 48, 4:30",274.6,280.3,6277,48,4),("star 48, 5:17",321.8,327.5,6277,48,4),("cube",385,435,18702,190,3),("ball",455,518,19879,202,3),("icon 256",35,95,32768,256,4),("icon 192",180,270,24576,192,4)):
    y=x[int(a*R):int(b*R)]; P=max(np.arange(g-6,g+6.1,.25),key=lambda P:spec(y,P)); raw=w*c; pad=(raw+3)//4*4
    print(f"{n:15s} row {P:9.2f} samples; per byte: {P/raw:.4f} unpadded ({raw}), {P/pad:.4f} padded ({pad})")
D="sources/community-wiki/docs/"
im=np.asarray(Image.open(D+"hearthstone-heroes-warcraft-2015-04-27.png").convert("RGBA").resize((256,256),Image.LANCZOS)).astype(float)
print("B. Hearthstone icon, 35 to 96 s: likeness of each byte-wide slot in time (32 samples; 128 to a pixel) with each colour, icon mirrored")
s0=64; rows=x[s0:s0+264*256*128].reshape(264,256,128)[52:140]
z=lambda a:(a-a.mean())/np.sqrt(((a-a.mean())**2).sum())
st=lambda a:np.diff(a,axis=1,append=a[:,:1])
for k in range(0,128,8):
    p=np.roll(rows.reshape(88,-1),-k,axis=1).reshape(88,256,128)[:,:,:16].mean(2)-rows.mean(2)
    o=[]
    for name,m in (("mir",im[:,::-1]),):
        for c in range(4):
            y=50; s=m[y:y+88,:,c]; f=np.fft.irfft((np.fft.rfft(z(st(s)+1e-9*np.arange(256)),axis=1)*np.fft.rfft(z(st(p)),axis=1).conj()).sum(0),256); q=abs(f).argmax(); o.append(f"{'RGBA'[c]} {f[q]:+.3f}@{q}")
    print(f"slot {k:3d}:", "  ".join(o))
