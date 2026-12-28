"""DEPTH's 100 sounds one by one: 2.5 s pieces of the three recordings, every 1.25 s, laid over each sound at speed 1 (and backwards). Then a clipped copy of DELOCK against DELOCK. python depth100.py > depth100.txt"""
from lib import *
def dec(f): return np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(R),"-f","f32le","-"],capture_output=True).stdout,np.float32)
D=[dec(P+"analysis/depth/sounds/%03d.flac"%i) for i in range(1,101)]; Lp=2*R+R//2; n=next_fast_len(3*Lp); 
def ev(x,m): x=np.pad(x[:m],(0,m-len(x[:m]))); return clean(x)
X=[ev(d,n) for d in D]; EX=[np.cumsum(np.r_[0.,x.astype(float)**2]) for x in X]; FX=np.stack([rfft(x) for x in X]); E=np.stack([1/np.sqrt(np.maximum(e[Lp:]-e[:-Lp],.02*Lp)) for e in EX]); best={0:[],1:[]}
def run(y,lab,step):
    for i in range(0,len(y)-Lp+1,step):
        s=y[i:i+Lp]/np.linalg.norm(y[i:i+Lp])
        for d in (0,1): c=np.abs(irfft(FX*rfft(s[::-1] if d else s,n).conj(),n)[:,:n-Lp+1]*E); j=int(c.max(1).argmax()); best[d].append((float(c[j].max()),lab,round(i/R,2),j+1,round(int(c[j].argmax())/R,3)))
def rec(nm): a=recording(nm); y=resample(a,int(round(len(a)/8820*R))); y=irfft(flat(rfft(y),len(y)),len(y)); return env(y,.05*y.std())
for nm in ("long","early","late"): run(rec(nm),nm,Lp//2)
print("%d pieces x 100 sounds"%len(best[0])); [print({0:"forwards",1:"backwards"}[d],"best:","; ".join("%.3f %s %.1f s in sound %d at %.2f s"%b for b in sorted(best[d],reverse=True)[:5])) for d in (0,1)]
print("control: DEPTH's own joined video, 60 pieces of 2.5 s from 100 s on"); best={0:[],1:[]}; v=dec_part=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss","100","-t","75","-i",P+"one-offs/twitter/depth-joined/DEPTH concat full length-k77jUxAMAo0.mp4","-ac","1","-ar",str(R),"-f","f32le","-"],capture_output=True).stdout,np.float32); run(clean(v),"video",Lp//2); print("   forwards middle %.2f, best %.2f; backwards best %.2f"%(np.median([b[0] for b in best[0]]),max(best[0])[0],max(best[1])[0]))
q=dec(P+"one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4"); m=next_fast_len(2*len(q)); Y=clean(q); FY=rfft(Y,m); e=np.cumsum(np.r_[0.,Y.astype(float)**2]); e=np.sqrt(e[NP:]-e[:-NP]); o=[]; z=clean(np.clip(q,-.1*q.std(),.1*q.std()).astype(np.float32))
for i in range(0,len(q)-NP,NP): s=z[i:i+NP]/np.linalg.norm(z[i:i+NP]); c=irfft(FY*rfft(s,m).conj(),m)[:len(e)]/e; o.append((float(c[max(0,i-5):i+6].max()),float(np.abs(np.delete(c,range(max(0,i-50),i+50))).max())))
print("control: DELOCK clipped by us to two levels, against DELOCK: right place %.2f to %.2f, best wrong place %.2f"%(min(o)[0],max(o)[0],max(b for _,b in o)))
print("the leads: the neighbouring pieces at the same alignment (a true copy would hold there too; these places are the last third of a second of the sound)")
for nm,t,snd,at in (("late",5.0,37,1.95),("late",6.25,80,2.181),("late",0.,69,2.36)):
    y=rec(nm); x=X[snd-1]; o=[]
    for dt in (-1.25,-2.0):
        a,b=t+dt,at+dt
        if a<0 or b<0: continue
        s=y[int(a*R):int(a*R)+Lp]; s=s/np.linalg.norm(s); k=int(b*R); o.append("%+.2f s: %.3f"%(dt,max(abs(float(x[j:j+Lp]@s))/np.sqrt(max(float((x[j:j+Lp]**2).sum()),.02*Lp)) for j in range(max(0,k-6),k+7))))
    print("  ",nm,t,"in sound",snd,"sound lasts %.2f s;"%(len(D[snd-1])/R),"; ".join(o))
