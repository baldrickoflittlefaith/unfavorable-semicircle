"""Reads every soundtrack once: python prep.py LIST PART PARTS -> HE/w/ID.f32 (2,000 a second, channels side by side) and HE/f/ID.npz (loudness by pitch)."""
from lib import *; import time
os.makedirs(W+"w",exist_ok=True); os.makedirs(W+"f",exist_ok=True); L=[l.rstrip("\n").split("\t") for l in open(sys.argv[1])]; a,b=int(sys.argv[2]),int(sys.argv[3]); t0=time.time()
for r in L[a::b]:
    k,ch,f=r[0],min(2,int(r[2])),r[4]
    if os.path.exists(W+"f/%s.npz"%k): continue
    p=subprocess.Popen(["nice","ffmpeg","-nostdin","-v","error","-y","-threads","1","-i",f if f[0]=="/" else P+f,"-map","0:a:0","-ac",str(ch),"-ar","8000","-f","f32le","-","-map","0:a:0","-ac",str(ch),"-ar","2000","-f","f32le",W+"w/%s.f32"%k],stdout=subprocess.PIPE)
    n=8000*500; over=NF; tail=np.zeros((0,ch),np.float32); M=[]; same=0.
    step=n    # 2,000 rows of 1/4 s
    while True:
        q=p.stdout.read((step+over-len(tail))*4*ch); z=np.concatenate([tail,np.frombuffer(q[:len(q)//(4*ch)*4*ch],np.float32).reshape(-1,ch)]); last=len(z)<step+over
        if ch==2: same=max(same,float(np.abs(z[:,0]-z[:,1]).max()) if len(z) else 0)
        M.append(np.stack([power(z[:,c],8000,False)[:2000] for c in range(ch)]))
        if last: break
        tail=z[step:].copy()
    p.stdout.close(); p.wait(); x=np.memmap(W+"w/%s.f32"%k,np.float32,"r").reshape(-1,ch) if os.path.getsize(W+"w/%s.f32"%k) else np.zeros((0,ch),np.float32); Q=[]; s=R*500
    for i in range(0,max(len(x),1),s): z=np.array(x[i:i+s+NF]); Q.append(np.stack([power(z[:,c],R,True)[:2000] for c in range(ch)]) if len(z)>=NF else np.zeros((ch,0,NB),np.float32))
    c=1 if ch==1 or same<.002 else 2; np.savez(W+"f/%s.npz"%k,mid=np.concatenate(M,1)[:c],low=np.concatenate(Q,1)[:c],ch=ch,use=c); print(k,"%.0f s, %d channel(s), %d used, %.0f s so far"%(len(x)/R,ch,c,time.time()-t0),f[-50:],flush=True)
