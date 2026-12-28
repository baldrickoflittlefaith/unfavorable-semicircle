"""python figure.py : line.png (where each 8 s of the long recording is found in REDLOC, searched freely) and an MP3 of one passage in HARVEST, REDLOC and DELOCK, all at REDLOC's speed."""
from redloc import *; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
S=8820; Q=2.05031; C=1.0342; T0,D=140,50
r=dec("one-offs/second-channel/REDLOC-xYmtkMeqjxk.webm"); d=dec("one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4")
def part(s,q,c): a=(T0+c)/q; k=s[int(a*S):int((a+D/q)*S)]; return resample(k,D*S)
# DELOCK's place, from speed.py: second 180 of the long recording is second 55.75 of DELOCK, 3.12 times
rows=(("HARVEST's 549-second recording, plays averaged",x[T0*S:(T0+D)*S]),("REDLOC, slowed 2.05 times by us",part(r,Q,C)),("DELOCK, slowed 3.12 times by us",part(d,3.1236,55.75*3.1236-180)))
plt.rcParams.update({"font.size":13}); L=8*R; fig,ax=plt.subplots(1,2,figsize=(12,6),sharey=True)
for a,nm,s,q in ((ax[0],"REDLOC, slowed 2.0503 times",r,2.0503),(ax[1],"DELOCK, slowed 3.1236 times",d,3.1236)):
    y=even(resample(np.pad(s,(0,S)),int((len(s)+S)*q*R/S))); m=next_fast_len(len(y)+L); Y=rfft(y,m); e=np.cumsum(np.r_[0.,y**2]); e=np.sqrt(e[L:]-e[:-L]); e=np.maximum(e,.2*np.median(e)); P=[]
    for i in range(3*R,len(X)-L,L): c=irfft(Y*rfft(X[i:i+L]/np.linalg.norm(X[i:i+L]),m).conj(),m)[:len(e)]/e; k=int(np.abs(c).argmax()); P.append((i/R,k/R/q))
    P=np.array(P); u=P[:,1]*q-P[:,0]; g=max((np.abs(u-v)<.15).sum() for v in u); print(nm,"%d of %d pieces on one line"%(g,len(P))); a.plot(P[:,0],P[:,1],"o",ms=6,color="#2a78d6"); a.set_title("%s:\n%d of %d pieces on one line"%(nm,g,len(P)),loc="left"); a.set_xlabel("Seconds into HARVEST's recording"); a.grid(alpha=.25)
    for w in ("top","right"): a.spines[w].set_visible(False)
ax[0].set_ylabel("Best match found at, seconds into the video"); plt.tight_layout(); plt.savefig("line.png",dpi=90)
o=[]
for t,s in rows: y=resample(s,int(len(s)/Q)); y=y/np.abs(y).max()*.6; f=np.minimum(1,np.minimum(np.arange(len(y)),np.arange(len(y))[::-1])/800); o+=[y*f,np.zeros(S//2)]
z=(np.concatenate(o)*30000).astype("<i2").tobytes(); subprocess.run(["ffmpeg","-v","error","-y","-f","s16le","-ar",str(S),"-ac","1","-i","-","-ar","22050","-b:a","64k","harvest-then-redloc-then-delock-same-passage.mp3"],input=z)
