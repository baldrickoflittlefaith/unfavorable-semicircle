import csv,re,sys,glob,json,subprocess,datetime as D,numpy as np,collections as C
S="/tmp/work"; sr=16000
T={r["youtube_id"]:r for r in csv.DictReader(open("transcripts/retranscribed.csv",encoding="utf-8"))}
print("== small seasons")
for m in csv.reader(l for l in open("transcripts/original-unnamed-series.csv",encoding="utf-8") if not l.startswith("#")):
    if len(m)>=8 and m[1] in("18","19","24","25","26"):
        r=T[re.sub(r"(\.f\d+)?\.\w+$","",m[7])[-11:]]; print(m[1],D.datetime.fromtimestamp(int(m[2]),D.timezone.utc).strftime("%b%d %H:%M:%S"),r["title"],r["transcript"],"| old",r["old_transcript"],r["status"],r["audio_md5"][:8],m[3:6])
print("== Caesar on POINT, NIL, BRILL")
U="ABCDEFGHIJKLMNOPQRSTUVWXYZ"; words=["LOVE","JALVINSACH","JALVIN","JALV","LOCK","BRILL","POINT","MOTH","DELOCK","RELOCK","BRINE"]
p=open("transcripts/point.txt").read().strip(); n=open("transcripts/nil.txt").read().strip(); rng=np.random.default_rng(1)
def hits(t): return {(w,k):t2.count(w) for k in range(26) for t2 in [re.sub("[A-Z]",lambda m:U[(U.index(m[0])+k)%26],t)] for w in words if w in t2}
def longest(t):
    b=(0,)
    for k in range(26):
        t2="".join(U[(U.index(c)+k)%26] if c in U else c for c in t)
        for w in words:
            for l in range(len(w),2,-1):
                if w[:l] in t2: b=max(b,(l,w,k)); break
    return b
print("POINT",hits(p),longest(p)); print("NIL",hits(n)); print("shuffled POINT, times LOVE appears at any shift:",sum(any(a=="LOVE" for a,_ in hits("".join(rng.permutation(list(p))))) for _ in range(100)),"/100")
print("letters only POINT",hits(re.sub("[^A-Z]","",p)),longest(re.sub("[^A-Z]","",p)))
print("== voices vs alphabet recording")
x=np.load(S+"/ph/x.npy"); seg=json.load(open("viewer/review/segments.json"))
tm={s["letter"]:x[int((s["start"]-.03)*sr):int((s["start"]+max(s["length"],.3)+.05)*sr)] for s in seg}
def bp(a): 
    F=np.fft.rfft(a); f=np.fft.rfftfreq(len(a),1/sr); F[(f<90)|(f>1700)]=0; return np.fft.irfft(F,len(a))
tm={k:bp(v) for k,v in tm.items()}
for name in("LOCK","DELOCK","MAX_TEND","REDLOC","RELOCK","574016"):
    fs=[f for f in glob.glob("one-offs/*/*") if re.search(r"(?<![A-Z])"+name.replace("_",".")+r"(?![A-Z])",f)]
    for f in fs[:1]:
        for ch in(0,1):
            a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-t","40","-i",f,"-map","0:a:0","-af",f"pan=mono|c0=c{ch}","-ar",str(sr),"-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
            if len(a)<sr: continue
            a=bp(a); N=1<<(len(a)+sr).bit_length(); FA=np.fft.rfft(a,N); cs=np.concatenate([[0],np.cumsum(a*a)]); H=[]
            for c,t in tm.items():
                q=np.fft.irfft(FA*np.conj(np.fft.rfft(t,N)),N)[:len(a)-len(t)]; e=np.sqrt(np.maximum(cs[len(t):len(t)+len(q)]-cs[:len(q)],1e-6))*np.linalg.norm(t); r=np.abs(q)/e
                while r.max()>.6: i=int(r.argmax()); H.append((r[i],i/sr,c)); r[max(0,i-3000):i+3000]=0
            H.sort(reverse=True); keep=[]
            for h in H:
                if all(abs(h[1]-k[1])>.3 for k in keep): keep.append(h)
            keep.sort(key=lambda h:h[1]); print(name,"ch",ch,"".join(k[2] for k in keep)[:60],[(k[2],round(k[1],1),round(k[0],2)) for k in keep][:14])
