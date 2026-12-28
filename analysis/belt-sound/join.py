"""python3 -I join.py WORK: join BELT 15, 2 and 9 into one recording. Prints the seam checks first.
Offsets (samples at 44.1 kHz): 15 at 0, 2 at 14677000, 9 at 14677000+1658485 = 16335485."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
w=sys.argv[1]; here=os.path.dirname(os.path.abspath(__file__))
P2=14677000; P9=P2+1658485; L=16337920
A,B,C=(f32(belt(n,w)) for n in (15,2,9))
# 15 against 9 directly: the only stretch both cover
n=L-P9
for c in (0,1):
    a=np.diff(A[-n:,c]); best=[]
    for k in range(-300,301):
        s=a[300:n-301]; t=np.diff(C[300+k:n-300+k,c])[:len(s)]; best.append(float(s@t)/float(np.sqrt((s@s)*(t@t))+1e-20))
    print('15 end vs 9 start, channel',c,f'{n} samples ({n/SR*1000:.0f} ms): score at predicted offset {best[300]:.2f}, best within 300 samples {max(best):.2f} at {int(np.argmax(best))-300:+d}')
# loudness of 2 matched to 15 before the seam and to 9 after it
def g(x,y): return float((x*y).sum()/(y*y).sum())
S1=P9-SR; S2=L+SR   # use 2 as the bridge from 1 s before to 1 s after
g1=g(A[S1-4*SR:S1],B[S1-4*SR-P2:S1-P2]); g2=g(C[S2-P9:S2-P9+4*SR],B[S2-P2:S2-P2+4*SR]); print('gain of 2 to match 15',g1,'and 9',g2)
out=np.zeros((P9+L,2),np.float32); out[:S1]=A[:S1]; out[S2:]=C[S2-P9:]
ramp=np.linspace(g1,g2,S2-S1)[:,None].astype(np.float32); out[S1:S2]=B[S1-P2:S2-P2]*ramp
F=441
for s,X,Y in ((S1,A[S1-F:S1],B[S1-F-P2:S1-P2]*g1),(S2,None,None)):
    f=np.linspace(0,1,F)[:,None].astype(np.float32)
    if X is not None: out[s-F:s]=X*(1-f)+Y*f
    else: out[s:s+F]=B[s-P2:s-P2+F]*g2*(1-f)+out[s:s+F]*f
pk=float(np.abs(out).max()); print('peak',pk,'seconds',len(out)/SR); out*=min(1,0.99/pk)
r=np.round(out*32767).astype('<i2').tobytes()
ff=['ffmpeg','-v','error','-y','-f','s16le','-ar','44100','-ac','2','-i','-','-bitexact']
subprocess.run(ff+['-c:a','flac','-compression_level','8',here+'/belt-15-2-9.flac'],input=r,check=True)
subprocess.run(ff+['-ss','345','-t','50','-c:a','libmp3lame','-b:a','128k',here+'/belt-15-2-9-clip.mp3'],input=r,check=True)
