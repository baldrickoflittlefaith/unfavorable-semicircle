"""2: the tones of the averaged recordings, with the finder of harvest-notes/lib.py. python tones.py WORK > tones.txt   (also writes tones.json)
SURE = in the average and in both halves; WEAKER = in the average and one half. Then overtones are taken out: within 25 cents of 2 to 9 times a lower tone that sounds for half its length.
Slide = pitch of the last third against the first third, cents. Luck: the two halves slid against each other 100 times; and the same finder on hiss elsewhere in HARVEST."""
import sys,os,json,numpy as np; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"../harvest-notes")); sys.dont_write_bytecode=True
from lib import R,stft,tracks; from scipy.signal import resample_poly; W=sys.argv[1]
def tr(x): t,f,P=stft(x*32768 if abs(x).max()<2 else x,700); return tracks(P,f,t,20,650)
def same(m,n): return min(m[1],n[1])-max(m[0],n[0])>.5*max(m[1]-m[0],n[1]-n[0]) and abs(1200*np.log2(m[2]/n[2]))<=25 and abs(m[0]-n[0])<=.3 and abs(m[1]-n[1])<=.3
def slide(x,m):
    def c(a,b):
        y=x[int(a*R):int(b*R)]; y=y*np.hanning(len(y)); P=np.abs(np.fft.rfft(y,1<<17))**2; f=np.fft.rfftfreq(1<<17,1/R); k=(f>m[2]*.93)&(f<m[2]*1.07); q=np.clip(P[k]-2*np.median(P[(f>m[2]/1.33)&(f<m[2]*1.33)]),0,None); return (f[k]*q).sum()/max(q.sum(),1e-9)
    a,b=m[0]-.2,m[1]+.2; d=(b-a)/3; u,v=c(a,a+d),c(b-d,b); return 1200*np.log2(v/u) if u>0 and v>0 else float("nan")
def overtone(m,al):
    for n in al:
        if n is m or n[2]>=m[2]*.75: continue
        k=round(m[2]/n[2])
        if 2<=k<=9 and abs(1200*np.log2(m[2]/n[2]/k))<=25 and min(m[1],n[1])-max(m[0],n[0])>=.5*(m[1]-m[0]): return k,n[2]
O={}
for nm in ("early","late"):
    z=np.load(W+"/avg_%s.npz"%nm); x,a,b=[z[k].astype(float) for k in ("avg","a","b")]; al,ha,hb=tr(x),tr(a),tr(b); L=len(x)/R; O[nm]=[]
    print("\n%s, %.0f s: found %d in the average, %d and %d in the halves"%(nm.upper(),L,len(al),len(ha),len(hb)))
    for m in al:
        sa,sb=any(same(m,n) for n in ha),any(same(m,n) for n in hb); st="SURE" if sa and sb else "WEAKER" if sa or sb else "-"; ov=overtone(m,al)
        O[nm].append(dict(a=float(m[0]-.2),b=float(m[1]+.2),f=m[2],db=m[3],st=st,over=ov and ov[0],slide=float(slide(x,m))))
    for q in O[nm]: print("  %6.1f to %6.1f s  %6.1f Hz  slide %+4.0f cents  %4.1f dB  %-6s %s"%(q["a"],q["b"],q["f"],q["slide"],q["db"],q["st"],"%d times a lower tone"%q["over"] if q["over"] else ""))
    c=[]; rng=np.random.default_rng(1)
    for d in rng.uniform(5,L-5,100): h2=[((n[0]+d)%L,(n[0]+d)%L+n[1]-n[0],n[2]) for n in hb]; c.append(sum(any(same(m,n) for n in h2) for m in ha))
    print("  tones in both halves %d; with one half slid by a random time: middle %d, most %d"%(sum(any(same(m,n) for n in hb) for m in ha),np.median(c),max(c)))
    s=[q for q in O[nm] if not q["over"]]; print("  without overtones: sure %d, weaker %d, in the average only %d"%tuple(sum(q["st"]==k for q in s) for k in ("SURE","WEAKER","-")))
X=np.memmap(W+"/h44.s16",np.int16,"r")
for t in (3447,8000,10600,23800,26500): x=resample_poly(np.asarray(X[t*44100:(t+100)*44100],float),1,5); q=tr(x); print("hiss elsewhere, 100 s from %d s: %d tones found, strongest %.1f dB"%(t,len(q),max([m[3] for m in q],default=0)))
json.dump(O,open("tones.json","w"))
