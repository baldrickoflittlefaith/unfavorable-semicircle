"""How uncertain is each chord of RUN, and which songs are near?  nice python -B analysis/run-song/fuzzy.py RUN.mp4 choco-data.zip > analysis/run-song/fuzzy.txt"""
import sys,os,json,re,zipfile,subprocess,numpy as np
rng=np.random.default_rng(3); N="C Db D Eb E F Gb G Ab A Bb B".split(); T=4.03
r=subprocess.run(["ffmpeg","-nostdin","-v","error","-ss","48.7","-t","97","-i",sys.argv[1],"-ac","1","-ar","4000","-f","f32le","-"],capture_output=True).stdout; x=np.frombuffer(r,np.float32)
W=np.full((24,12),-3/9.)                                  # chord number = 2 x root + minor
for k in range(12):
    for m in (0,1): W[2*k+m,[k,(k+(3 if m else 4))%12,(k+7)%12]]=1
name=lambda c:N[c//2]+("m" if c%2 else "")
def chroma(a,b):
    s=x[int(a*4000):int(b*4000)]; n=1<<16; P=np.abs(np.fft.rfft(s*np.hanning(len(s)),n)); f=np.arange(len(P))*4000/n; m=69+12*np.log2(np.maximum(f,1)/440); o=np.zeros(12)
    for q in range(39,72): o[q%12]+=np.log(P[abs(m-q)<.2].max()/np.median(P[(abs(m-q)>.35)&(abs(m-q)<.65)]))
    return o-o.mean()
F=np.array([chroma(i*T+.3,(i+1)*T-.1) for i in range(24)])@W.T
form=[0,1,2,3]+[4,5]*4+[0,1,2,3]*3; form=np.array(form); lab=["A1","A2","A3","A4","B1","B2"]; S=np.zeros((6,24)); one=np.zeros(6)
want=[12,16,12,11,2,7]
for p in range(6):
    v=F[form==p]; d=v[rng.integers(0,len(v),(4000,len(v)))].mean(1).argmax(1); S[p]=np.bincount(d,minlength=24)/4000; one[p]=np.mean(v.argmax(1)==want[p])
    o=np.argsort(-S[p])[:4]; print(lab[p],"listed",name(want[p]),"; single places read so: %d of %d"%(round(one[p]*len(v)),len(v)),"; from the repeats:",", ".join("%s %.0f%%"%(name(c),100*S[p,c]) for c in o if S[p,c]>.005))
S=.98*S+.02/24; L=np.log(S*24)
base=dict(zip("CDEFGAB",(0,2,4,5,7,9,11)))
def tok(v):
    m=re.match(r"^([A-G])([#b]*)(?::?(.*))?$",v.strip())
    if not m: return None
    q=m[3] or ""; mi=bool(re.match(r"(min|m(?!aj)|dim|hdim|-)",q)) or ("b3" in q and not re.match("maj",q)); return (base[m[1]]+m[2].count("#")-m[2].count("b"))%12*2+mi
seqs=[];meta=[];z=zipfile.ZipFile(sys.argv[2])
for n in z.namelist():
    if not n.endswith(".jams"): continue
    try: j=json.loads(z.read(n))
    except Exception: continue
    for a in j.get("annotations",[]):
        if "chord" not in a.get("namespace",""): continue
        d=a["data"]; d=d if isinstance(d,list) else [dict(value=v) for v in d.get("value",[])]; o=[]
        for e in d:
            t=tok(e["value"]) if isinstance(e.get("value"),str) else None
            if t is not None and (not o or o[-1]!=t): o.append(t)
        if len(o)>=6: seqs.append(o); fm=j.get("file_metadata",{}); meta.append((str(fm.get("artist",""))[:30]+" - "+str(fm.get("title",""))[:40]).strip(" -")+" ["+os.path.basename(n)[:-5]+"]"); break
G=[24]*3; flat=[];st=[]
for s in seqs: st.append(len(flat)); flat+=s+G
flat=np.array(flat); st=np.array(st); print(len(seqs),"songs,",len(flat)-3*len(seqs),"chords")
KEY=[np.where(flat==24,24,(flat-2*k)%24) for k in range(12)]
def run(M,q):                                              # M: places x 24 scores; q: places in order. best score of a passage per song and key
    M=np.c_[M,np.full(len(M),-50.)]; out=np.zeros((12,len(st)))
    for k in range(12):
        f=KEY[k]; D=[]
        for i,p in enumerate(q):
            s=M[p][f]; 
            if i==0: d=s.copy()
            else:
                a=D[-1]; b=np.r_[-99,a[:-1]]; b=np.maximum(b,np.r_[-99,-99,a[:-2]]-2)
                if i>1: b=np.maximum(b,np.r_[-99,D[-2][:-1]]-2)
                d=s+b
            D.append(d)
        out[k]=np.maximum.reduceat(np.maximum(D[-1],D[-2]-2),st)
    return out
Q1=[0,1,2,3,4,5,4,5]; Q2=[4,5,4,5,0,1,2,3]
def score(M): a,b=run(M,Q1),run(M,Q2); return a.max(0),b.max(0),(a+b).max(0)
R=score(L); top=[max(L[p].max() for p in [q]) for q in range(6)]; print("a perfect match would score Q1 %.1f, Q3 %.1f"%(sum(top[p] for p in Q1),2*sum(top[p] for p in Q1)))
# invented queries: same pattern, same sharpness, chords drawn from one major key by their frequency in the collection
deg=np.array([0,5,9,10,14,19]); K=np.stack([np.isin(k,deg) for k in KEY]); fr=np.zeros(24)
for s in seqs:
    s=np.array(s); k=int(np.argmax([np.isin((s-2*k)%24,deg).mean() for k in range(12)])); fr+=np.bincount((s-2*k)%24,minlength=24)
p=fr[deg]/fr[deg].sum(); print("chords of a key by frequency:",dict(zip("I ii iii IV V vi".split(),p.round(3).tolist())))
Z=[]
for _ in range(200):
    while 1:
        a,b,c,d,e=rng.choice(deg,5,p=p)
        if a!=b and a!=c and d!=e and c!=d and e!=a and b!=c: break
    M=np.zeros((6,24))
    for q,(c0,w) in enumerate(zip((a,b,a,c,d,e),want)):     # each place keeps its own uncertainty, moved to the new root; relative confusions keep their distance
        same=(c0%2==w%2); sh=(c0//2-w//2)%12
        M[q]=np.roll(L[q].reshape(12,2),sh,0).ravel() if same else np.roll(L[q].reshape(12,2)[:,::-1],sh,0).ravel()
    Z.append([v.max() for v in score(M)])
Z=np.array(Z)
for i,n in enumerate(("Q1 first turn","Q2 second turn","Q3 both, one key")):
    o=np.argsort(-R[i])[:8]; print("%s: best %.1f; invented queries reach at best %.1f on average, 95%% stay under %.1f; as good or better: %.0f%%"%(n,R[i].max(),Z[:,i].mean(),np.quantile(Z[:,i],.95),100*np.mean(Z[:,i]>=R[i].max()))); [print("    %.1f  %s"%(R[i][q],meta[q])) for q in o]
