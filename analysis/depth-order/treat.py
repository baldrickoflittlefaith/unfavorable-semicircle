"""Check V2: write the treatments. VENV/python -I treat.py VOICEHUNT WORKDIR OUTDIR JALVINSACH LOCUS0"""
import sys,subprocess,os;sys.path.insert(0,sys.argv[1]);from vlib import *;import soundfile as sf
W,O=sys.argv[2:4];os.makedirs(O,exist_ok=True);cuts=[tuple(map(float,l.split())) for l in open(W+"/cuts.txt")];n=0
def rd(p,ss,af):
    return np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(ss),"-t","23.06","-i",p,"-vn","-af",af,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,np.float32).copy()
T=[(f"s{s}",f"aresample=44100,asetrate={int(44100*s)},aresample=16000",s) for s in (.8,.9,1,1.12,1.25)]+[(f"p{k:+d}",f"rubberband=pitch={2**(k/12):.5f}",1) for k in (-4,-2,2,4)]
for name,p,ss in (("depth",W+"/joined.wav",0),("jalv",sys.argv[4],3000),("locus",sys.argv[5],9000)):
    for t,af,sp in T:
        a=rd(p,ss,af)
        for den in (0,1):
            y=a-a.mean()
            if den:y=denoise(torch.from_numpy(y)[None].to(D))[0].cpu().numpy()
            for b in (0,1):
                for i,(u,v) in [(-1,(0,1e9))]+list(enumerate(cuts)):
                    q=y[int(max(0,u/sp-.05)*SR):int(min(1e6,v/sp+.1)*SR)];q=q[::-1] if b else q;q=np.pad(q/(np.quantile(np.abs(q),.999)+1e-6)*.7,6400).clip(-1,1);sf.write(f"{O}/{name}_{'all' if i<0 else 'w%02d'%i}_{t}_d{den}_{'back' if b else 'fwd'}.wav",q.astype(np.float32),SR);n+=1
print(n)
