"""Round 2: noise with the sound before the cut, until the depth between loud and quiet is RAPID's.  PY -B analysis/rapid-voice/round2.py WORK make | controls | rapid"""
import sys,os,json,glob,numpy as np; W,mode=sys.argv[1:3]; sys.argv=[sys.argv[0],W,"lib"]; sys.path.insert(0,"analysis/rapid-voice"); import make as M,features as F
SR=44100; L=48*SR; H=json.load(open(W+"/h.json")); J=F.NAMES.index("loudness: change"); depth=lambda y:F.piece(y,0)[:,J].mean(); R=np.fromfile(W+"/rapid-webm.f32","<f4").astype(float)[SR:49*SR]; AIM=depth(R)
def damage2(s,seed,first=None):
    rng=np.random.default_rng(seed+7); A=np.fft.rfft(s/s.std()); no=np.fft.irfft(np.abs(A)*np.exp(2j*np.pi*rng.random(len(A))),len(s)); y=first if first is not None else M.damage(s,seed,H)[0]; d=depth(y); lo,hi=-2.5,1.5; a=None
    if d>AIM+.03:
        for _ in range(6):
            a=(lo+hi)/2; y=M.damage(s/s.std()+np.exp(a)*no,seed,H,rounds=4)[0]; d=depth(y)
            if abs(d-AIM)<=.03: break
            lo,hi=(a,hi) if d>AIM else (lo,a)
    return y,(0 if a is None else float(np.exp(a))),d
if __name__=="__main__":
    if mode=="make":
        os.makedirs(W+"/e",exist_ok=True); print("RAPID's depth",round(AIM,3))
        for i,l in enumerate(open(W+"/list.tsv")):
            r=l.rstrip("\n").split("\t")
            if os.path.exists(f"{W}/e/{r[0]}.npy"): continue
            y,a,d=damage2(np.load(f"{W}/k/{r[0]}.npy").astype(float),1000+i,np.load(f"{W}/d/{r[0]}.npy").astype(float)); np.save(f"{W}/e/{r[0]}.npy",y.astype("f4")); c,t=M.check(y); print(*r,f"noise {a:.2f}",f"depth {d:.2f}",*[f"{k}:{'yes' if v else 'NO'}" for k,v in c.items()],sep="\t",flush=True)
    else:
        import subprocess; K=json.load(open("analysis/rapid-voice/rule2.json"))
        def say(n,x): s=np.clip((F.piece(x,0)-np.array(K["m"]))/np.array(K["s"]),-4,4)@np.array(K["w"])+K["b"]; print(f"{n}: {s.mean():+.2f}, limit {K['limit']:+.2f}: {'speech' if s.mean()>K['limit'] else 'refused'}; windows {np.round(s,2).tolist()}",flush=True)
        rd=lambda f,a,d:np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(a),"-t",str(d),"-i",f,"-map","0:a:0","-ar","44100","-ac","2","-f","f32le","-"],capture_output=True,stdin=subprocess.DEVNULL).stdout,"<f4").reshape(-1,2).astype(float).mean(1)
        if mode=="controls":
            for n,x in (("CREM",rd("one-offs/second-channel/CREM-XCDr5WjuMbw.webm",0,40.7)),("BELT 2",rd("stabilitory-newing-BELT/⊕BELT 2.mp4",322,48))): x=np.tile(x,2)[:L]; y,a,d=damage2(x,77); say(f"{n}, damaged (noise {a:.2f}, depth {d:.2f})",y)
        else: say("RAPID, WebM (counts)",R); say("RAPID, MP4",np.fromfile(W+"/rapid-mp4.f32","<f4").reshape(-1,2)[:,0].astype(float)[SR:49*SR]*1.424)
