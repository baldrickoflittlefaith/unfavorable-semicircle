import csv,re,sys,glob,numpy as np,collections as C
R=sys.argv[1]; AL="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"; ALT="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
T={r["youtube_id"]:r for r in csv.DictReader(open(R+"/transcripts/retranscribed.csv",encoding="utf-8"))}
sq=C.defaultdict(list)
for m in csv.reader(l for l in open(R+"/transcripts/original-unnamed-series.csv",encoding="utf-8") if not l.startswith("#")):
    if len(m)>=8: t=T[re.sub(r"(\.f\d+)?\.\w+$","",m[7])[-11:]]["transcript"]; sq["s"+m[1]].append(t if len(t)==1 else "-")
b=["-"]*29274
for r in T.values():
    m=re.search(r"BRILL\s*(\d+)$",r["title"])
    if m: b[int(m[1])]=r["transcript"] if len(r["transcript"])==1 else "-"
D={k:"".join(v) for k,v in sq.items() if sum(c!="-" for c in v)>200}; D["s07"]=D["s07"]; D["BRILL"]="".join(b); D["NIL"]=open(R+"/transcripts/nil.txt").read().strip(); D["POINT"]=open(R+"/transcripts/point.txt").read().strip()
def val(s,al): return np.array([al.index(c) if c in al else -1 for c in s])
def ac(v):
    g=v>=0; x=np.where(g,v,0).astype(float); x[g]-=x[g].mean(); x[g]/=x[g].std(); n=1<<(2*len(x)).bit_length()
    f=np.fft.rfft(x,n); h=np.fft.rfft(g.astype(float),n); a=np.fft.irfft(abs(f)**2,n)[1:len(x)*4//5]; c=np.fft.irfft(abs(h)**2,n)[1:len(x)*4//5]; return a/np.sqrt(np.maximum(c,1))
from math import erfc,sqrt
def thr(n): 
    z=0
    while n*erfc(z/sqrt(2))>.05: z+=.01
    return z
print("PICTURE TEST: neighbour similarity by value, at every spacing")
for al,nm in((AL,"A=0..9=35"),(ALT,"0=0..Z=35")):
    for k,s in D.items(): z=ac(val(s,al)); print(nm,k,len(s),"adjacent z %.1f  max |z| %.1f at %d (needs > %.1f)"%(z[0],abs(z).max(),abs(z).argmax()+1,thr(len(z))))
# positive control: a smooth 36-level picture hidden 1 column in 50, plus noise columns
rng=np.random.default_rng(0); yy,xx=np.mgrid[:24,:25]; pic=np.clip(18+14*np.sin(yy/4)*np.cos(xx/5)+rng.normal(0,3,yy.shape),0,35).astype(int).ravel(); v=rng.integers(0,36,30000); v[3::50]=pic; z=ac(v); print("control (1 picture column in 50): max |z| %.1f at %d"%(abs(z).max(),abs(z).argmax()+1))
print("KEY TEST: (a-b) and (a+b) mod 36 between series at every overlap >=300")
def ch(v,k): return np.where(v>=0,np.exp(2j*np.pi*k*v/36),0)
def pair(a,b,sign):
    n=1<<(len(a)+len(b)).bit_length(); ga=np.fft.fft((a>=0)*1.,n); gb=np.fft.fft((b>=0)*1.,n); N=np.fft.ifft(ga*np.conj(gb)).real; q=0
    for k in range(1,19):
        A=np.fft.fft(ch(a,k),n); y=ch(b,k); B=np.fft.fft(y if sign<0 else np.conj(y),n); q=q+(2 if k<18 else 1)*abs(np.fft.ifft(A*np.conj(B)))**2
    ok=N>300; return np.where(ok,q/np.maximum(N,1),0),ok.sum()   # ~chi-square, 35 df
ks=[k for k in D if k not in("s06","s09","s10","s17","s08")]; best=[]; tot=0
for i,p in enumerate(ks):
    for q in ks[i+1:]:
        for sg in(-1,1):
            c,n=pair(val(D[p],AL),val(D[q],AL),sg); tot+=n; best.append((c.max(),p,q,"a-b" if sg<0 else "a+b",int(c.argmax())))
best.sort(reverse=True); z=lambda c:((c/35)**(1/3)-(1-2/315))/np.sqrt(2/315); print("offsets tried",tot,"needs z >",round(thr(tot),1)); [print(round(b[0]),"z %.1f"%z(b[0]),*b[1:]) for b in best[:5]]
a=val(D["BRILL"],AL); key=val(D["NIL"],AL); msg=np.array([AL.index(c) for c in ("THEQUICKBROWNFOXANDTHELAZYDOGWENTTOSEAINASMALLBOAT"*30)]); a2=a.copy(); w=key[5000:5000+len(msg)]; a2[1000:1000+len(msg)]=np.where(w>=0,(msg+w)%36,-1); c,_=pair(a2,key,-1); print("control (1,470-letter message in BRILL keyed by NIL): z %.1f"%z(c.max()))
