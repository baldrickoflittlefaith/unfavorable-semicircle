"""Second check of BELT 18, by the coordinator. WORK as in run.sh.   nice PYTHON -B analysis/files-on-sounds/lead_check.py WORK > analysis/files-on-sounds/lead_check.txt
The 860 bytes are cut in four; each quarter is sought by itself in the whole left channel. Mark, written first: all four lie in order, 215 bytes (0.0232 s) apart, at both times, each at 0.8 or more; of 40 other stretches of the same map, drawn by lot, none has two quarters in order."""
import numpy as np,subprocess,sys
B=np.memmap(sys.argv[1]+'/c.bin','u1','r'); r=[l.split('\t') for l in open(sys.argv[1]+'/c.tsv') if 'stock/21bb796881d4' in l][0]; o=int(r[0]); n=int(r[1])
x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','stabilitory-newing-BELT/⊕BELT 18.mp4','-ac','2','-ar','44100','-f','f32le','-'],capture_output=True,check=True).stdout,'<f4').reshape(-1,2)[:,0].astype(float)
N=1<<int(np.ceil(np.log2(len(x)+4096))); X=np.fft.rfft(x,N); cs=np.r_[0,np.cumsum(x)]; cq=np.r_[0,np.cumsum(x*x)]
def seek(b):
    h=b.astype('i1').astype(float); w=np.interp(np.arange(0,len(h)-1,9268.5/44100),np.arange(len(h)),h); w=w-w.mean(); L=len(w)
    if w.std()<1: return None
    c=np.fft.irfft(X*np.conj(np.fft.rfft(w,N)),N)[:len(x)-L]; v=np.sqrt(np.maximum(cq[L:]-cq[:-L]-(cs[L:]-cs[:-L])**2/L,1e-9))[:len(c)]; v=np.maximum(v,np.median(v)*.2); c=c/(v*np.sqrt((w*w).sum())); out=[]
    for _ in range(2): i=int(c.argmax()); out.append((i/44100,float(c[i]))); c[max(0,i-2000):i+2000]=-1
    return sorted(out)
def four(a): return [seek(np.asarray(B[o+a+k*215:o+a+(k+1)*215])) for k in range(4)]
q=four(986880)
for k,z in enumerate(q): print('quarter',k+1,[(round(t,4),round(c,3)) for t,c in z])
print('spacing at the two times:',[[round(q[k+1][j][0]-q[k][j][0],4) for k in range(3)] for j in (0,1)],'expected',round(215/9268.5,4))
g=np.random.default_rng(18); hits=0; best=0; m=0
while m<40:
    a=int(g.integers(0,n-900)); z=four(a)
    if any(y is None for y in z): continue
    m+=1; best=max(best,max(c for y in z for _,c in y)); hits+=any(abs(z[k+1][j][0]-z[k][i][0]-215/9268.5)<.0005 for k in range(3) for i in (0,1) for j in (0,1))
print('other stretches with two quarters in order:',hits,'of 40; best single quarter %.3f'%best)
