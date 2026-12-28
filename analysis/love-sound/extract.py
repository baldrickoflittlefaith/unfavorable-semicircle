# Melody and chords of LOVE, read separately in each pass. Marks: TUNE-CHECKS.txt.  usage: python extract.py LOVE.f32 > extract.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,song
from scipy import signal as sg
from scipy.ndimage import median_filter as mf
SR=44100; x=np.fromfile(sys.argv[1],'f4'); b=song.sides(x,True); sr=SR/16; y=sg.resample_poly(b,1,16); T=len(y)/sr
f,t,Z=sg.stft(y,sr,nperseg=1024,noverlap=1024-64,nfft=8192); P=np.abs(Z)**2+1e-7; dead=np.log(P).max(0)<-9
B=.8528; h=B/2; N='A A# B C C# D D# E F F# G G#'.split(); nm=lambda k:N[k%12]+str(4+(k+9)//12)
ks=np.arange(-40,16); lo=440*2**((ks+.28-.4)/12); hi=440*2**((ks+.28+.4)/12)
Q=np.log(np.array([P[(f>=a)&(f<=c)].max(0) if ((f>=a)&(f<=c)).any() else P[np.argmin(abs(f-(a+c)/2))] for a,c in zip(lo,hi)]))
Q-=mf(Q,(13,1)); hz=440*2**((ks+.28)/12)
def slot(t0,d):                                    # average strength of each note from t0 for d seconds
    w=(t>=t0)&(t<t0+d)&~dead; return Q[:,w].mean(1) if w.sum()>3 else np.full(len(ks),np.nan)
def cor(a,c):
    ok=np.isfinite(a)&np.isfinite(c); return np.corrcoef(a[ok],c[ok])[0,1] if ok.sum()>50 else np.nan
rng=np.random.default_rng(1); mid=(hz>130)&(hz<520); low=(hz>=40)&(hz<=130)
def piece(t0): return np.stack([slot(t0+j*h,h) for j in range(8)])[:,hz>130]
print('1. WHERE IT REPEATS, 4-beat pieces (match; share of 200 wrong places beaten)')
for A,l in(('0:00 -> 0:27',27.29),('0:00 -> 1:08',68.22),('0:27 -> 1:08',40.93)):
    print(A,'later by',l)
    for s in np.arange(0 if A[3]=='0' else 27.29,T-l-4*B,4*B):
        if s+l>T-4*B: break
        a=piece(s); r=cor(a,piece(s+l)); w=[cor(a,piece(u)) for u in rng.uniform(0,T-4*B-.1,200) if abs(u-s-l)>1 and abs(u-s)>1]; print('  %6.2f s  %.2f  %.0f%%'%(s,r,100*np.nanmean(np.array(w)<r)))
st=(0.,27.29,68.22); n=int(27.29/h)
def mel(t0,m,off=0): return [(-99 if np.isnan(v).all() else int(ks[m][np.argmax(v[m])])) for v in (slot(t0+j*h,h) for j in range(n))]
for ti,m in(('MELODY 130-520 Hz',mid),('BASS 40-130 Hz',low)):
    M=np.array([mel(s,m) for s in st]); ag=lambda R:np.mean([(len({*c})<3) and any(c.count(v)>1 and v!=-99 for v in c) for c in map(list,R.T)])
    real=ag(M); sl=[ag(np.stack([M[0],np.roll(M[1],i),np.roll(M[2],k)])) for i in range(4,n-4) for k in range(4,n-4) if abs(i-k)>3]
    print('\n2.',ti,'half beats where two passes agree: %.2f | slid: typical %.2f, 95%% below %.2f, highest %.2f'%(real,np.median(sl),np.percentile(sl,95),max(sl)))
    for j in range(0,n,8):
        print('bar %2d %5.1f s '%(j//8+1,j*h),' '.join((lambda c:(nm(max(set(c),key=c.count)) if max(c.count(v) for v in c if v!=-99)>1 else '.') if any(v!=-99 for v in c) else '-')(list(M[:,q])).ljust(4) for q in range(j,min(j+8,n))))
tri=[(N[r]+s,[(r+i)%12 for i in q]) for r in range(12) for s,q in((' major',(0,4,7)),(' minor',(0,3,7)))]
def chroma(t0):
    v=np.nanmean([slot(t0+j*h,h) for j in range(8)],0); c=np.zeros(12)
    for k,a,z in zip(ks,v,hz):
        if 40<=z<=520: c[k%12]+=max(a,0)
    return c/(np.linalg.norm(c)+1e-9)
def chord(c): s=sorted(((c[q].sum()-.5*np.delete(c,q).mean()*3,m) for m,q in tri),reverse=True); return s[0][1]
C=[[chroma(s+k*4*B) for k in range(8)] for s in st]; K=np.array([[chord(c) for c in p] for p in C])
ag=lambda K:np.mean([[K[a][k]==K[b][k] for k in range(8)] for a,b in((0,1),(0,2),(1,2))]); real=ag(K); sl=[ag([K[0],np.roll(K[1],i),np.roll(K[2],j)]) for i in range(1,8) for j in range(1,8) if i!=j]
print('\n3. CHORDS per 4 beats: passes agree %.2f | slid: typical %.2f, 95%% below %.2f'%(real,np.median(sl),np.percentile(sl,95)))
for k in range(8): m=np.mean([p[k] for p in C],0); print('bar',k+1,[str(K[a][k]) for a in range(3)],'averaged:',chord(m),'| strongest notes',' '.join('%s %.2f'%(N[i],m[i]) for i in np.argsort(-m)[:5]))
