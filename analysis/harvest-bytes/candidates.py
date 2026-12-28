"""Part 4 of CHECKS.txt: which soundtracks have a fixed pattern of 2, 3, 4, 6 or 8 parts at a steady rate?   python candidates.py LIST PROJECT > candidates.tsv
8 pieces of 6 s spread over the sound; power of the difference of neighbouring points; its lines from 100 to 6,000 Hz over 10 times the usual power within 40 Hz either side. LISTED: a line at f and one at k x f (k = 2, 3, 4, 6, 8) in at least 5 of 8 pieces, f the same within 1 part in 10,000 (or one step of the spectrum)."""
import sys,subprocess,numpy as np
from scipy.ndimage import median_filter
L=[l.rstrip("\n").split("\t") for l in open(sys.argv[1])]; print("sound\tseconds\tlisted lines: f (k; pieces; strength at f, at k x f)")
for r in L:
    f=r[4] if r[4][0]=="/" else sys.argv[2]+"/"+r[4]; d=float(r[1]) if r[1].replace(".","",1).isdigit() else 0
    if not d: d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout or 0)
    S=[]; n=6*48000
    for i in range(8):
        t=max(0,(d-6)*(i+.5)/8); x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-ss","%.2f"%t,"-i",f,"-t","6","-map","0:a:0","-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout,np.float32)
        if len(x)<n*.5 or x.std()<1e-5: continue
        q=np.diff(x.astype(float))**2; q=np.minimum(q,20*np.median(q)+1e-12) if np.median(q)>0 else q; w=np.zeros(n); q=(q-q.mean())*np.hanning(len(q)); w[:min(n,len(q))]=q[:n]; p=abs(np.fft.rfft(w)[600:36100])**2; S.append(p/(median_filter(p,481)+1e-30))   # 1/6 Hz a step, from 100 Hz
    out=[]
    if len(S)>=5:
        S=np.array(S); M=np.maximum(np.maximum(S,np.roll(S,1,1)),np.roll(S,-1,1)); hit=(M>10*1.44).sum(0)   # 1.44: mean over middle value of noise power
        for j in np.flatnonzero(hit>=5):
            F=j+600; 
            if np.median(M[:,j])<np.median(M[:,max(0,j-3):j+4],0).max(): continue
            for k in (2,3,4,6,8):
                c=F*k-600
                if c>=S.shape[1]-k: continue
                b=M[:,c-k+1:c+k].max(1); both=(b>14.4)&(M[:,j]>14.4)
                if both.sum()>=5: out.append((np.median(M[:,j]),F/6,k,int(both.sum()),np.median(b)))
        out.sort(reverse=True)
    print(f.split("/")[-1][:60],"%.0f"%d,"; ".join("%.2f Hz (%d; %d; %.0f, %.0f)"%(o[1],o[2],o[3],o[0],o[4]) for o in out[:6]) or "-",sep="\t",flush=True)
