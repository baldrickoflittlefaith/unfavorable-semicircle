"""3: what makes the tones. python what.py WORK FULL-READING.mp3 SPEECH.wav > what.txt   (after maintones.py)"""
import sys,os,json,subprocess,numpy as np; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"../harvest-notes")); sys.dont_write_bytecode=True
from lib import R,stft,tracks; from scipy.signal import resample_poly,butter,sosfiltfilt; from scipy.stats import rankdata; from scipy.ndimage import median_filter
W=sys.argv[1]; M=json.load(open("main.json")); Z={k:np.load(W+"/avg_%s.npz"%k)["avg"].astype(float) for k in ("early","late")}; rng=np.random.default_rng(4)
def spec(y,n=1<<16): y=y*np.hanning(len(y)); return np.fft.rfftfreq(n,1/R),np.abs(np.fft.rfft(y[:n],n))**2
print("a  ONE FACTOR FOR ALL"); C=[];F=[]
for nm in M:
    for q in M[nm]:
        f,P=spec(Z[nm][int(q["a"]*R):int(q["b"]*R)][:1<<16]); k=(f>20)&(f<590)
        for h in range(1,10): k&=abs(f-h*q["f"])>max(6,.05*h*q["f"])
        C.append((f[k]*P[k]).sum()/P[k].sum()); F.append(q["f"])
C,F=np.array(C),np.array(F); rk=lambda a,b: np.corrcoef(rankdata(a),rankdata(b))[0,1]; r=rk(F,C); L=[rk(F,rng.permutation(C)) for _ in range(5000)]
print("  centre of the hiss (20-590 Hz, tone and overtones left out) against the pitch of the tone: rank correlation %.2f; shuffled tones reach it in %.2f%%"%(r,100*np.mean(np.array(L)>=r)))
for lo,hi in ((40,100),(100,180),(180,500)): g=(F>=lo)&(F<hi); print("    tones %d to %d Hz: %d, middle centre of the hiss %.0f Hz"%(lo,hi,g.sum(),np.median(C[g])))
V={}
for nm,x in Z.items():
    x=x[:int(174*R)]; n=1<<int(np.ceil(np.log2(len(x)))); w=np.hanning(len(x)); f=np.fft.rfftfreq(n,1/R); P=np.abs(np.fft.rfft(x*w,n))**2; k=(f>2)&(f<200); P=np.convolve(P,np.ones(3)/3,"same"); d=10*np.log10(P[k]/median_filter(P[k],401)); V[nm]=(f[k],d); i=np.argsort(-d)[:300]; o=[]
    for j in i:
        if all(abs(f[k][j]-u)>.05 for u,_ in o): o.append((f[k][j],d[j]))
    print("  thin lines 2-200 Hz over the whole of %s: "%nm+", ".join("%.3f Hz %.0f dB"%q for q in sorted(o[:14])))
print("  a line in both averages, at one place within 0.02 Hz (highest of the weaker of the two): ",end=""); f,d=V["early"]; f2,d2=V["late"]; m=np.minimum(d,np.interp(f,f2,d2)); j=int(m.argmax()); print("%.3f Hz %.1f dB; same with the late one slid by 1 Hz: %.1f dB"%(f[j],m[j],np.minimum(d,np.interp(f+1,f2,d2)).max()))

print("b  SPEECH SLOWED")
def main(al):     # the rules of maintones.py that do not need two halves
    def over(m): return any(n is not m and n[2]<.75*m[2] and 2<=round(m[2]/n[2])<=9 and abs(1200*np.log2(m[2]/n[2]/round(m[2]/n[2])))<=25 and min(m[1],n[1])-max(m[0],n[0])>=.5*(m[1]-m[0]) for n in al)
    c=sorted([m for m in al if m[3]>=13 and not 590<m[2]<660 and not over(m)],key=lambda m:-m[3]); k=[]
    for q in c:
        if not any(min(q[1],o[1])-max(q[0],o[0])>.5*(q[1]-q[0]) for o in k): k.append(q)
    return sorted(k)
def slide(x,m):
    def c(a,b):
        f,P=spec(x[int(max(0,a)*R):int(b*R)][:1<<16],1<<16); k=(f>m[2]*.93)&(f<m[2]*1.07); q=np.clip(P[k]-2*np.median(P[(f>m[2]/1.33)&(f<m[2]*1.33)]),0,None); return (f[k]*q).sum()/max(q.sum(),1e-9)
    a,b=m[0]-.2,m[1]+.2; d=(b-a)/3; u,v=c(a,a+d),c(b-d,b); return abs(1200*np.log2(v/u)) if u>0 and v>0 else 0
def five(k,s):
    f=np.array([m[2] for m in k]); a=np.array([m[0]-.2 for m in k]); b=np.array([m[1]+.2 for m in k]); l=b-a; j=abs(12*np.log2(f[1:]/f[:-1])); T=np.zeros(int((b.max()-a[0])*100)+1,bool)
    for u,v in zip(a,b): T[int((u-a[0])*100):int((v-a[0])*100)]=1
    return [12*np.log2(np.quantile(f,.95)/np.quantile(f,.05)),np.median(j),np.median(s),100*(1-T.mean()),100*np.mean((j>3)&(a[1:]-b[:-1]<.1*l[:-1]))]
names=["range of the tones, semitones","middle jump, semitones","middle slide, cents","time without a tone, %","joins that jump over 3 semitones with no gap, %"]
def tr(x): t,f,P=stft(x,700); return tracks(P,f,t,20,650)
H={}
for nm,x in Z.items():
    k=[m for m in main(tr(x[:int(174*R)])) if not (128<m[2]<145 and m[1]-m[0]<1.35)]; H[nm]=(len(k),five(k,[slide(x,m) for m in k])); print("  %s: %d tones; "%(nm,len(k))+"; ".join("%s %.0f"%q for q in zip(names,H[nm][1])))
def load(p): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",p,"-ac","1","-ar","44100","-t","70","-f","f32le","-"],capture_output=True,check=True).stdout,"<f4").astype(float)*20000
res={}
for lab,p in (("the 67 s reading",sys.argv[2]),("a public speech",sys.argv[3])):
    y=load(p); best=None
    for k in (5,8,12,18):      # speed chosen on the first 25 s, so that the middle tone lasts as long as in HARVEST
        al=main(tr(resample_poly(y[:25*44100],k,5))); l=np.median([m[1]-m[0]+.4 for m in al]) if len(al)>5 else 99
        if best is None or abs(np.log(l/2.4))<abs(np.log(best[0]/2.4)): best=(l,k)
    k=best[1]; z=resample_poly(y,k,5); al=main(tr(z)); best=(np.median([m[1]-m[0]+.4 for m in al]),k,al,z)
    l,k,al,z=best; s=[slide(z,m) for m in al]; n=33; Q=np.array([five(al[i:i+n],s[i:i+n]) for i in range(0,len(al)-n+1,3)]); res[lab]=np.quantile(Q,(.05,.95),axis=0) if len(Q)>1 else np.array([Q[0],Q[0]]); print("  CONTROL %s slowed %d times: %d tones, middle length %.1f s; runs of %d tones, middle 90%%: "%(lab,k,len(al),l,n)+"; ".join("%s %.0f to %.0f"%(a,*b) for a,b in zip(names,res[lab].T)))
for nm,(n,v) in H.items(): I=[[lo<=x<=hi for x,lo,hi in zip(v,*q)] for q in res.values()]; print("  %s inside the reading's range in %d of 5, the speech's in %d of 5; outside both in %d"%(nm,sum(I[0]),sum(I[1]),sum(not(a or b) for a,b in zip(*I))))

print("d  SYNTHESISER: joins and wave shape"); wd=[]
G=np.arange(.02,1.3,.02)
def envl(x,f0): t=np.arange(len(x))/R; so=butter(2,7,fs=R,output="sos"); return np.abs(sosfiltfilt(so,x*np.exp(-2j*np.pi*f0*t)))[::88]   # 7 Hz wide, 0.01 s steps
def ramp(e,rise):
    t=np.arange(len(e))*.01; b=(9e99,0)
    for w in G:
        for c in np.arange(.5,1.5,.03):
            m=np.clip((t-c)/w+.5,0,1); m=m if rise else 1-m; A=np.c_[m,np.ones(len(t))]; s,rs,*_=np.linalg.lstsq(A,e,rcond=None); rr=((A@s-e)**2).sum()
            if s[0]>0 and rr<b[0]: b=(rr,w)
    return b[1]
for nm,x in Z.items():
    k=M[nm]
    for p,q in zip(k[:-1],k[1:]):
        if abs(q["a"]-p["b"])<.6 and abs(12*np.log2(q["f"]/p["f"]))>2 and min(p["db"],q["db"])>=14:
            t=(q["a"]+p["b"])/2; y=x[int((t-1)*R):int((t+1)*R)]; wd.append((ramp(envl(y,p["f"]),False),ramp(envl(y,q["f"]),True),nm,t))
print("  joins between neighbours: "+"; ".join("%s %.1f s: old tone fades in %.2f s, new one rises in %.2f s"%(c,d,a,b) for a,b,c,d in wd)); w=np.array([max(a,b) for a,b,*_ in wd]); print("  %d joins; slower of the two under 0.1 s: %.0f%%, over 0.3 s: %.0f%%, middle %.2f s"%(len(w),100*(w<.1).mean(),100*(w>.3).mean(),np.median(w)))
x0=np.zeros(2*R); t=np.arange(2*R)/R; x0[R:]=np.sin(2*np.pi*150*t[R:]); print("  what the method gives for a sharp step made by us: %.2f s"%ramp(envl(x0,150),True))
S=[]
for nm in M:
    for q in M[nm]:
        if q["db"]>=15 and 80<q["f"]<340:
            f,P=spec(Z[nm][int(q["a"]*R):int(q["b"]*R)][:1<<16]); v=[]
            for h in range(2,8):
                g=h*q["f"]; k=abs(f-g)<.02*g; bg=np.median(P[(f>g/1.2)&(f<g*1.2)]); v.append(10*np.log10(P[k].mean()/bg) if min(abs(g-u) for u in (625,1250,1875))>12 and g<2400 else np.nan)
            S.append((q["f"],v))
B=np.array([v for _,v in S]); print("  %d tones over 15 dB; middle height of overtone 2 to 7 over the hiss: "%len(S)+", ".join("%.1f"%u for u in np.nanmedian(B,0))+" dB"); rn=[];rh=[]
for i in range(len(S)):
    for j in range(i):
        if abs(12*np.log2(S[i][0]/S[j][0]))<3: continue
        a,b=B[i],B[j]; g=~np.isnan(a)&~np.isnan(b)
        if g.sum()>=5: rn.append(np.corrcoef(a[g],b[g])[0,1])
        ha=np.arange(2,8)*S[i][0]; hb=np.arange(2,8)*S[j][0]; g=~np.isnan(a)&(ha>=hb[0])&(ha<=hb[-1]); nb=~np.isnan(b)
        if g.sum()>=4: rh.append(np.corrcoef(a[g],np.interp(ha[g],hb[nb],b[nb]))[0,1])
print("  overtone pattern alike between tones over 3 semitones apart: by overtone number %.2f (%d pairs), by place in Hz %.2f (%d pairs)"%(np.median(rn),len(rn),np.median(rh),len(rh)))
