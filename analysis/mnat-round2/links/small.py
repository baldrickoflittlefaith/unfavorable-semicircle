"T8 and T11. Run from the project folder."
import numpy as np,subprocess,glob,collections
from scipy.signal import welch,stft,find_peaks
def snd(f,ch,ss=None,t=None,rate=44100):
    c=["ffmpeg","-nostdin","-v","error"]+(["-ss",str(ss)] if ss else [])+(["-t",str(t)] if t else [])+["-i",f,"-map","0:a:0","-af","pan=mono|c0=c%d"%ch,"-ar",str(rate),"-f","f32le","-"];return np.frombuffer(subprocess.run(c,stdout=subprocess.PIPE).stdout,np.float32)
f=glob.glob("one-offs/second-channel/ZUFCHO*")[0];x=snd(f,0)
F,P=welch(x,44100,nperseg=8192);b=lambda a,c:P[(F>=a)&(F<c)].mean()
print("ZUFCHO left: power under 200 Hz %.1f%%; mean level of 600-1,600 Hz against 200-600: %.1f dB, against 1,600-2,500: %.1f dB"%(100*P[F<200].sum()/P.sum(),10*np.log10(b(600,1600)/b(200,600)),10*np.log10(b(600,1600)/b(1600,2500))))
for a,c in((0,2.81),(.44,2.62)):
    y=x[int(a*44100):int(c*44100)];print("   %.2f to %.2f s: samples at 0.99 or more %.1f%%, at 0.95 or more %.1f%%, at 0.7 or more %.1f%%"%(a,c,*(100*(abs(y)>=q).mean() for q in(.99,.95,.7))))
print("   by band, dB against 0-200:",[(a,round(10*np.log10(b(a,a+200)/b(0,200)),1)) for a in range(0,3000,200)])
e=np.abs(np.convolve(np.abs(np.fft.irfft(np.where((np.fft.rfftfreq(len(x),1/44100)>200)&(np.fft.rfftfreq(len(x),1/44100)<3500),np.fft.rfft(x),0),len(x))),np.ones(1764)/1764,"same"));p,_=find_peaks(e[int(.44*44100):int(2.62*44100)],prominence=.25*e.max(),distance=4000);print("   loudness peaks in the phrase (0.04 s mean, a quarter of the highest):",[round(.44+i/44100,2) for i in p])
f=[g for g in glob.glob("archive-org/unfavorable-semicircle-archive/extracted/*/Third YouTube/*COEF*")][0];x=snd(f,0,217,23)
h=int(44100*.01);w,t,Z=stft(x,44100,nperseg=4096,noverlap=4096-h,nfft=16384);A=20*np.log10(np.abs(Z)+1e-9);m=(w>=800)&(w<=3300);n2=0;S=[]
for i in range(A.shape[1]):
    a=A[m,i];p,_=find_peaks(a,prominence=6);
    if not len(p):continue
    o=p[np.argsort(-a[p])];n2+=len(o)>1 and a[o[1]]>=a[o[0]]-10
    S.append(int(round(25*np.log2(w[m][o[0]]/1000))))
print("COEF 3:37 to 4:00: moments %d; second tone within 10 dB in %.1f%%"%(len(S),100*n2/len(S)))
q=[S[0]];run=1;H=[]
for a in S[1:]:
    if a==(H[-1] if H else None):continue
    H.append(a)
def aba(s):s=[a for i,a in enumerate(s) if i==0 or a!=s[i-1]];return np.mean([s[i]==s[i-2] for i in range(2,len(s))])
rng=np.random.default_rng(1);k=[]
for _ in range(500):k.append(aba(list(rng.permutation(H))))
txt=[c for c in open("analysis/widths-and-delock/texts/neo.txt",encoding="utf-8",errors="ignore").read().lower() if "a"<=c<="z"];txt=["i" if c=="j" else c for c in txt[2000:202000]]
print("   changes of tone %d, of %d kinds; A-B-A %.1f%%; same tones shuffled %.1f%% (highest of 500: %.1f%%); English letters %.1f%%; steps of 1 or 2: %.1f%%"%(len(H),len(set(H)),100*aba(H),100*np.mean(k),100*max(k),100*aba(txt),100*np.mean([abs(a-b)<=2 for a,b in zip(H,H[1:])])))
