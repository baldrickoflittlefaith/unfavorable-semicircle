# ADDED AFTER extract.py: its bass band reads F/E everywhere, so the chord names lean on a steady rumble.
# 1 is the low hum there all the time?  2 chords again from 130-520 Hz only.  3 play the solid notes as plain tones.
# usage: python extract2.py LOVE.f32 OUT.mp3 > extract2.txt
import sys,os,io,contextlib,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
with contextlib.redirect_stdout(io.StringIO()): from extract import *
out=[]
top=[nm(int(ks[low][np.nanargmax(v[low])])) for v in (slot(j*h,h) for j in range(int(T/h)-1)) if np.isfinite(v).all()]
from collections import Counter; print('1. strongest low note in every half beat of the whole sound:',Counter(top).most_common(6),'of',len(top))
def chroma2(t0):
    v=np.nanmean([slot(t0+j*h,h) for j in range(8)],0); c=np.zeros(12)
    for k,a,z in zip(ks,v,hz):
        if 130<=z<=520: c[k%12]+=max(a,0)
    return c/(np.linalg.norm(c)+1e-9)
C=[[chroma2(s+k*4*B) for k in range(8)] for s in st]; K=np.array([[chord(c) for c in p] for p in C])
real=ag(K); sl=[ag([K[0],np.roll(K[1],i),np.roll(K[2],j)]) for i in range(1,8) for j in range(1,8) if i!=j]
print('2. chords from the middle band only: passes agree %.2f | slid: typical %.2f, 95%% below %.2f'%(real,np.median(sl),np.percentile(sl,95)))
for k in range(8): m=np.mean([p[k] for p in C],0); print('  bar',k+1,[str(K[a][k]) for a in range(3)],'strongest',' '.join('%s %.2f'%(N[i],m[i]) for i in np.argsort(-m)[:5]))
M=np.array([mel(s,mid) for s in st]); sr2=44100; o=np.zeros(int((n*h+1)*sr2)); prev=None; ph=0.; amp=0.; F=0.
tgt=[(lambda c:max(set(c),key=c.count) if max(c.count(v) for v in c)>1 and max(set(c),key=c.count)!=-99 else None)(list(M[:,j])) for j in range(n)]
for i in range(len(o)):
    j=min(int(i/sr2/h),n-1) if i/sr2<n*h else None; k=tgt[j] if j is not None else None
    if k is not None: q=440*2**((k+.28)/12); F=q if amp<.01 else F+(q-F)*.0008
    amp+=((.3 if k is not None else 0.)-amp)*.0006; ph+=2*np.pi*F/sr2; o[i]=amp*(np.sin(ph)+.3*np.sin(2*ph))
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','44100','-ac','1','-i','-','-c:a','libmp3lame','-b:a','96k',sys.argv[2]],input=o.astype('f4').tobytes(),check=True)
print('3. played',sum(k is not None for k in tgt),'of',n,'half beats; the rest are silent')
