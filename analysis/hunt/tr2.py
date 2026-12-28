import sys,re,json,csv,subprocess,numpy as np
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
S,P=sys.argv[1:]; sr=16000; d=Path(P)/"archive-org/unfavorablesemicircle_201912/youtube2"
x=np.load(S+"/ph/x.npy"); seg=json.load(open(P+"/viewer/review/segments.json")); N=1<<18; f=np.fft.rfftfreq(N,1/sr); band=(f>90)&(f<1700)
def F(a): a=np.fft.rfft(a,N)*band; return a
T={}
for s in seg:
    a=x[int((s["start"]-.03)*sr):int((s["start"]+max(s["length"],.3)+.05)*sr)]; b=np.fft.irfft(F(a),N)[:len(a)]; T[s["letter"]]=(np.fft.rfft(b,N),np.linalg.norm(b),len(b))
def one(p):
    raw=subprocess.run(["ffmpeg","-nostdin","-v","error","-t","14","-i",str(p),"-map","0:a:0","-ac","1","-ar",str(sr),"-f","f32le","-"],capture_output=True).stdout; a=np.frombuffer(raw,np.float32).astype(float)
    if len(a)<sr or a.std()<1e-6: return p,[("silent",0,0)],len(a)/sr
    b=np.fft.irfft(F(a),N)[:len(a)]; A=np.fft.rfft(b,N); cs=np.concatenate([[0],np.cumsum(b*b)]); r=[]
    for c,(t,n,L) in T.items():
        q=np.fft.irfft(A*np.conj(t),N)[:len(b)-L]; e=np.sqrt(np.maximum(cs[L:L+len(q)]-cs[:len(q)],cs[-1]*1e-3))*n; v=np.abs(q)/e; i=int(v.argmax()); r.append((c,round(float(v[i]),3),round(i/sr,2)))
    return p,sorted(r,key=lambda k:-k[1])[:3],len(a)/sr
fs=[p for p in d.iterdir() if re.search(r"♐ ?BRILL \d+-",p.name) or re.match(r"♐?\s*\d{5,6}-",p.name)]
def lab(m):
    h=sorted((t,c) for c,v,t in m if v>.9)
    return 'ABC' if [c for _,c in h][:2]==['A','B'] else h[0][1] if len(h)==1 else ''
with ThreadPoolExecutor(6) as ex: R=list(ex.map(one,fs))
num=lambda p:int(re.search(r"(\d+)-",p.name)[1]); R.sort(key=lambda r:("BRILL" not in r[0].name,num(r[0])))
b=[r for r in R if "BRILL" in r[0].name]; print(len(b),"BRILL",num(b[0][0]),num(b[-1][0]),"missing",sorted(set(range(num(b[0][0]),num(b[-1][0])+1))-{num(r[0]) for r in b})); print("lowest top score",min(r[1][0][1] for r in b),"closest runner-up gap",min(r[1][0][1]-r[1][1][1] for r in b if len(r[1])>1))
print(" ".join(lab(r[1]) or "?" for r in b)); print("ABC",sum(lab(r[1])=="ABC" for r in b),"unclear",[(r[0].name[:14],r[1]) for r in b if not lab(r[1])])
for r in R[len(b):]: print(r[0].name[:14],round(r[2],1),r[1])
with open(P+"/transcripts/brill-second-channel.csv","w",newline="",encoding="utf-8") as g:
    w=csv.writer(g); w.writerow(["title","youtube_id","transcript","match_score"]); [w.writerow([f"♐BRILL {num(r[0])}",r[0].stem[-11:],lab(r[1]),r[1][0][1]]) for r in b]
