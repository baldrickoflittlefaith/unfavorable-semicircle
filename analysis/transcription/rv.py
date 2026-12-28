import csv,sys,json,subprocess,pickle,numpy as np
S,V=sys.argv[1:]; A,lab,mem,path=pickle.load(open(S+"/clips.pkl","rb")); L="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
def dec(p): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",p,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32).astype(float)
def c(a,b):
    m=1<<(len(a)+len(b)).bit_length(); return np.abs(np.fft.irfft(np.fft.rfft(a,m)*np.conj(np.fft.rfft(b,m)),m)).max()/np.linalg.norm(a)/np.linalg.norm(b)
W=[dec(f"{V}/review/clip{i:02}.wav") for i in range(36)]; H={}
for r in csv.DictReader(open(V+"/../transcripts/retranscribed.csv",encoding="utf-8")):
    if len(r["transcript"])==1 and r["status"]!="kept (not checked)": H[r["audio_md5"]]=r["transcript"]
bad=0;lo=1
for h,ch in H.items():
    if h not in A: continue
    q=[c(A[h],w) for w in W]; bad+=L[int(np.argmax(q))]!=ch; lo=min(lo,max(q))
print("source clips",len(H),"mismatched to page clip",bad,"lowest score",round(lo,3)); print("lengths",min(len(w) for w in W)/16000,max(len(w) for w in W)/16000)
