import pickle,sys,re,csv,subprocess,collections,numpy as np
from concurrent.futures import ThreadPoolExecutor
S,D=sys.argv[1:]; A,lab,mem,path=pickle.load(open(S+"/clips.pkl","rb")); R=pickle.load(open(S+"/rec.pkl","rb"))
AL="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
def full(h): return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",path[mem[h][0]],"-map","0:a:0","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
ah=[h for h in lab if lab[h]==AL]; al=full(ah[0])
# independent check 1: count spoken segments in the alphabet clip by loudness alone
e=np.sqrt(np.convolve(al*al,np.ones(1600)/1600,"same"))
for th in(.05,.1,.15,.2):
    k=e>e.max()*th; st=np.flatnonzero(np.diff(k.astype(int))==1)/16000; g=[st[0]]
    for x in st[1:]:
        if x-g[-1]>1.0: g.append(x)
    print("threshold",th,"segments",len(g),[round(x,1) for x in g][:40])
good=[r for r in R if r[0][1]>.95]; one=[r for r in good if r[0][3]<1]; print("single recordings located",len(one),"min score",min(r[0][1] for r in one),"max runner-up",max(r[0][2] for r in one))
new={}
for ch,r in zip(AL,sorted(one,key=lambda r:r[0][0])):
    for h in r[4]: new[h]=ch
for r in good:
    if r[0][3]>1: [new.__setitem__(h,"ABC") for h in r[4]]
# independent check 2: every clip (not just one per group) must best match its own letter's position
def corr(a,b):
    m=1<<(len(a)+len(b)).bit_length(); a=a-a.mean();b=b-b.mean(); return np.abs(np.fft.irfft(np.fft.rfft(a,m)*np.conj(np.fft.rfft(b,m)),m)).max()/np.linalg.norm(a)/np.linalg.norm(b)
seg={c:al[int((r[0][0]-.15)*16000):int((r[0][0]+r[0][3]+.15)*16000)] for c,r in zip(AL,sorted(one,key=lambda r:r[0][0]))}
bad=0
for h,c in new.items():
    if len(c)==1:
        q={k:corr(A[h],s) for k,s in seg.items()}; bad+=max(q,key=q.get)!=c
print("clips",len(new),"disagree on recheck",bad)
rest=[h for h in mem if h not in lab and h not in new and h!="noaudio"]
print("alphabet clips",[(len(mem[h]),round(corr(full(h),al),3)) for h in ah])
long=[h for h in rest if len(A[h])>16000*6]
with ThreadPoolExecutor(6) as ex: LF=dict(zip(long,ex.map(full,long)))
for h in long: 
    s=corr(LF[h],al) if LF[h].std()>1e-6 else 0; print("long",len(mem[h]),round(len(LF[h])/16000,1),"s vs alphabet",round(s,3),path[mem[h][0]][-30:])
    if s>.95: new[h]=AL
left=[h for h in rest if h not in new]
def near(h):
    a=A[h]
    if a.std()<1e-6: return "silence",1.
    q=[(corr(a,A[y]),lab[y]) for y in lab if y in A and lab[y] not in(AL,) and A[y].std()>1e-6]; return max(q)[::-1]
snd={}
for h in left:
    l,s=near(h); print("left",len(mem[h]),round(len(A[h])/16000,1),l,round(s,2),path[mem[h][0]][-24:])
    if s>.95: snd[h]=l
tr={r[0]:r[2] for r in csv.reader(open(D+"/tomasf-transcription-with-audio-hashes.csv",encoding="utf-8"))}
wrong=collections.Counter();rows=[];C=collections.Counter()
for h,ids in mem.items():
    for i in ids:
        old=tr.get(i,""); n=new.get(h) or snd.get(h) or old
        st="unresolved" if not n else "filled" if not old else "corrected" if n!=old else "confirmed" if h in new else "kept (not checked)"
        if st=="corrected": wrong[(old,n)]+=1
        C[st]+=1; rows.append((i,re.sub(r"-?"+re.escape(i)+r"(\.f\d+)?\.\w+$","",path[i].split("/")[-1]),n,old,st,h))
rows.sort(key=lambda r:(r[1].startswith("♐BRILL"),r[1])); print(C); print(sum(wrong.values()),wrong.most_common())
with open(D+"/retranscribed.csv","w",newline="",encoding="utf-8") as f: w=csv.writer(f); w.writerow(["youtube_id","title","transcript","old_transcript","status","audio_md5"]); w.writerows(rows)
