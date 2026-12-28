"""vadline.py CODEDIR FILE.wav [speed] [beta]: silero-vad over a whole 16 kHz mono wav after noise reduction; lists stretches > .5"""
import sys; sys.path.insert(0,sys.argv[1]); from vlib import *; import soundfile as sf
x,sr=sf.read(sys.argv[2],dtype="float32"); sp=float(sys.argv[3]) if len(sys.argv)>3 else 1; x=torch.tensor(x,device=D); v=VAD(); W=int(10*SR*sp); L=int(12*SR*sp); P=[]
x=torch.nn.functional.pad(x,(int(SR*sp),L)); S=list(range(0,len(x)-L,W))
for i in range(0,len(S),64):
    a=torch.stack([x[s:s+L] for s in S[i:i+64]])[...,None]; y=norm(denoise(resample(a[...,0])))[0]; P.append(v(core(y)))
p=torch.cat(P).reshape(-1).cpu().numpy(); dt=512/SR; p=p[:]; t=np.arange(len(p))*dt*(10/(312*dt)); on=np.convolve(p,np.ones(5)/5,"same")>.5; s=None; out=[]
for i,o in enumerate(np.append(on,False)):
    if o and s is None: s=i
    if not o and s is not None: out.append((t[s]*sp,t[min(i,len(t)-1)]*sp,p[s:i].max())); s=None
m=[]
for a in out:
    if m and a[0]-m[-1][1]<1.5*sp: m[-1]=(m[-1][0],a[1],max(m[-1][2],a[2]),m[-1][3]+a[1]-a[0])
    else: m.append((*a,a[1]-a[0]))
print(f"speech share {on.mean():.3f}"); print(" ".join(f"{a:.1f}-{b:.1f}({d:.1f}s)" for a,b,c,d in m if d>.4))
