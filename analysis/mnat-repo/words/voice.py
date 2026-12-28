"""MAX TEND's opening: which of the 36 characters of the first channel's voice is each burst? No text is supplied.
References: single-character clips of the first channel (BRILL and the numbered videos), labelled by transcripts/retranscribed.csv; NREF clips for each of A to Z and 0 to 9.
The bursts are found by loudness above 100 Hz (the quiet text under the voice lies under 50 Hz). Each reference slides over each burst;
likeness 1 is identical. Mark: all bursts' best character leads the best other character by 0.1 in at least two of three sets.
Use, from the project folder: python3 analysis/mnat-repo/words/voice.py MAXTEND archive-org/first-channel-clips transcripts/retranscribed.csv"""
import sys,csv,glob,os,re,subprocess,resource,numpy as np
resource.setrlimit(resource.RLIMIT_AS,(3<<30,3<<30)); R=16000; AL="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"; NREF=3
f,folder,tr=sys.argv[1:4]
def load(p,t=None):
    a=["ffmpeg","-v","error","-nostdin","-i",p]+(["-t",str(t)] if t else [])+["-vn","-af","highpass=f=150,highpass=f=150,lowpass=f=6000","-ac","1","-ar",str(R),"-f","f32le","-"]; return np.frombuffer(subprocess.run(a,stdout=subprocess.PIPE).stdout,"<f4").astype(float)
files={os.path.basename(p)[:-4][-11:]:p for d in ("brill","original") for p in glob.glob(folder+"/"+d+"/*.mp4")}
refs={c:[] for c in AL}; seen=set()
for r in csv.DictReader(open(tr)):
    c=r["transcript"].strip().upper()
    if c in refs and len(refs[c])<NREF and r["youtube_id"] in files and (c,r["audio_md5"]) not in seen:
        seen.add((c,r["audio_md5"])); y=load(files[r["youtube_id"]])
        if len(y)<R//4 or y.std()<1e-4: continue
        e=np.sqrt(np.convolve(y**2,np.ones(400)/400,"same")); k=np.flatnonzero(e>.12*e.max()); refs[c].append(y[k[0]:k[-1]])
print("references:",{c:len(v) for c,v in refs.items() if len(v)<NREF} or "three for each of 36")
x=load(f,24); e=np.sqrt(np.convolve(x**2,np.ones(800)/800,"same")); g=e>.12*e.max(); idx=np.flatnonzero(g); B=[]; 
for i in idx:
    if B and i-B[-1][1]<R*.45: B[-1][1]=i
    else: B.append([i,i])
B=[b for b in B if b[1]-b[0]>R*.08]; print("bursts:",len(B),[round(b[0]/R,2) for b in B])
def like(t,s):
    n=len(t); 
    if len(s)<n: s=np.r_[s,np.zeros(n-len(s)+1)]
    N=1<<int(np.ceil(np.log2(len(s)+n))); c=np.fft.irfft(np.fft.rfft(s,N)*np.conj(np.fft.rfft(t,N)),N)[:len(s)-n+1]; cs=np.r_[0,np.cumsum(s**2)]; return float(np.max(np.abs(c)/np.sqrt((cs[n:]-cs[:-n])[:len(c)]*(t**2).sum()+1e-9)))
for k in range(NREF):
    out="";mar=[]
    for a,b in B:
        s=x[max(0,a-4000):b+4000]; q=sorted(((like(v[k],s),c) for c,v in refs.items() if len(v)>k),reverse=True); out+=q[0][1]; mar.append((round(q[0][0],2),q[1][1],round(q[1][0],2)))
    print("set",k+1,out,mar)
