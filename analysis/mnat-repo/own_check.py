"""Own check of two readings published by mnat (25 December 2026): the sound of DUAL
and the loop and opening of CLEAN's right channel. No code of mnat's is used.
Use: python3 own_check.py CLEAN_0.mp4 DUAL_5.mp4 [other copy of DUAL]"""
import subprocess,sys,numpy as np
def load(p,rate,ch,ss=0,t=None):
    a=["ffmpeg","-v","error","-nostdin","-ss",str(ss)]+(["-t",str(t)] if t else [])+["-i",p,"-vn","-ar",str(rate),"-f","f32le","-"]
    return np.frombuffer(subprocess.run(a,stdout=subprocess.PIPE).stdout,"<f4").reshape(-1,2)[:,ch].astype(float)
clean,*duals=sys.argv[1:]
# --- CLEAN, right channel. 147 samples per character. The tone at half the character rate is weakened by
# resampling, so sums of two neighbours are compared: that tone cancels in them.
x=128+128*load(clean,44100,1,0,60)
print("CLEAN: mean miss of the sums of neighbours, in steps, over 80 rounds")
def loop(ph,start,n=80):
    i=ph+147*(start+np.arange(21*n)); return np.median(x[i].reshape(n,21),0)
best={}
for w in ("stabilitory...hold...","stabilitory...gold...","stabilitory...bold...","stabilitory...told...","stabilitory...fold...","stabilitory...sold...","stabilitory...cold..."):
    s=np.array([ord(c) for c in w]); m=[]
    for ph in range(147):
        v=loop(ph,900); d=v+np.roll(v,-1); e=s+np.roll(s,-1)
        m+=[(np.abs(d-np.roll(e,k)).mean(),ph,k) for k in range(21)]
    m=min(m); print("  %-24s %.3f  (phase %d)"%(w,*m[:2])); best[w]=m
b=min(best.values()); v=loop(b[1],900); d=np.roll(v+np.roll(v,-1),-b[2])
print("  sums measured at '.g/h' and 'g/h o':",d[13].round(2),d[14].round(2),"| h predicts 150 215, g predicts 149 214")
# --- opening: 500 characters a second, five in a round
print("CLEAN opening: five heights in a round, at 88.2 samples each")
seg=x[int(.10*44100):int(.36*44100)]
import itertools
N=len(seg); tt=np.arange(N)/88.2
r=[]
for ph in np.arange(0,1,.05):
    k=np.arange(0,int(tt[-1])-1); y=np.interp((k+ph)*88.2,np.arange(N),seg); n=len(y)//5*5
    q=y[:n].reshape(-1,5); med=np.median(q,0); sp=np.abs(q-med).mean(); r.append((np.abs(np.diff(np.r_[med,med[0]])).sum(),ph,med.round(1),round(sp,2)))
for a in sorted(r,key=lambda a:-a[0])[:4]: print("  phase %.2f"%a[1],a[2],"spread",a[3])
print("  GREET =",[ord(c) for c in "GREET"])
# --- DUAL: long flat pieces
for p in duals:
    for ch in (0,1):
        y=load(p,1000,ch); y=np.convolve(y,np.ones(50)/50,"same")[::5]
        sd=np.array([y[i:i+40].std() for i in range(0,len(y)-40,20)]); flat=sd<.0012
        lv=[];i=0
        while i<len(flat):
            j=i
            while j<len(flat) and flat[j] and abs(y[j*20:j*20+40].mean()-y[i*20:i*20+40].mean())<.0018: j+=1
            if j-i>=6: lv.append((i*.1,(j-i)*.1,y[i*20+20:j*20+10].mean()))
            i=max(j,i+1)
        L=np.array([l[2] for l in lv]); w=L[np.abs(L)>.09]
        if len(w)<10: print("DUAL",ch,"few levels",len(w)); continue
        g=np.linspace(.0022,.0031,1801); c=[np.abs(w/s-np.round(w/s)).mean() for s in g]; s=g[int(np.argmin(c))]
        print("DUAL channel",ch,"levels",len(w),"unit %.5f miss %.3f (random 0.25)"%(s,min(c)))
        print("  ","".join(chr(int(128+round(l[2]/s))) if abs(l[2])>.05 else "_" for l in lv)[:200])
