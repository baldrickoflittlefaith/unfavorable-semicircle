import csv,re,collections,sys,subprocess,numpy as np,pickle
from concurrent.futures import ThreadPoolExecutor
S,D=sys.argv[1:]; fp={};path={}
for l in open(S+"/fp.tsv"):
    i,h,p=l.rstrip("\n").split("\t"); fp[i]=h; path[i]=p
tr={r[0]:r[2] for r in csv.reader(open(D+"/tomasf-transcription-with-audio-hashes.csv",encoding="utf-8"))}
lab={};mem=collections.defaultdict(list)
for i,h in fp.items():
    mem[h].append(i)
    if i in tr: lab[h]=tr[i]
def dec(h):
    a=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-t","15","-i",path[mem[h][0]],"-map","0:a:0","-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
    return h,a
with ThreadPoolExecutor(8) as ex: A=dict(ex.map(dec,[h for h in mem if h!="noaudio"]))
pickle.dump((A,lab,dict(mem),path),open(S+"/clips.pkl","wb"))
def ncc(a,b):
    a=a-a.mean();b=b-b.mean(); n=len(a)+len(b); m=1<<n.bit_length(); d=np.sqrt((a@a)*(b@b)); 
    return 0 if d<1e-9 else np.abs(np.fft.irfft(np.fft.rfft(a,m)*np.conj(np.fft.rfft(b,m)),m)).max()/d
c1=[h for h in lab if h in A and re.fullmatch("[A-Z0-9]",lab[h])]; un=[h for h in A if h not in lab]
print("labelled clips",len(lab),"single-char",len(c1),"per char",sorted(collections.Counter(lab[h] for h in c1).items()))
print("labelled non-char",collections.Counter(lab[h] for h in lab if not re.fullmatch("[A-Z0-9]",lab[h])).most_common(12)); print("noaudio",len(mem.get("noaudio",[])))
print("exact-match untranscribed",[(lab[h],sum(i not in tr for i in mem[h])) for h in lab if any(i not in tr for i in mem[h])])
M=np.array([[ncc(A[x],A[y]) if x!=y else 0 for y in c1] for x in c1]); L=np.array([lab[h] for h in c1])
b=M.argmax(1); s=M.max(1); print("leave-one-out waveform: acc",(L[b]==L).mean()); 
for t in(.5,.7,.8,.9): k=s>=t; print("  >=",t,k.sum(),"correct",(L[b]==L)[k].sum())
print("unlabelled clips: videos, seconds, rms dB, best label, score, second-label score")
for h in sorted(un,key=lambda h:-len(mem[h])):
    q=np.array([ncc(A[h],A[y]) for y in c1]); o=q.argmax(); o2=max(q[L!=L[o]]); a=A[h]
    print(len(mem[h]),"BRILL" if "BRILL" in path[mem[h][0]] else "num",round(len(a)/16000,1),round(20*np.log10(a.std()+1e-9)) if len(a) else None,L[o],round(q[o],2),round(o2,2),sep=" | ")
