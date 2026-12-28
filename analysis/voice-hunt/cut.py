"""cut.py CODEDIR ITEMS.tsv WINDOWS.tsv OUTDIR: windows (id ch speed rev den start seconds, tab separated, start in source seconds, length in output seconds; den: 0 raw, 1 noise-reduced, 2 noise-reduced twice + 100-4000 Hz) -> 16 kHz wav files named by the row"""
import sys,os,subprocess; sys.path.insert(0,sys.argv[1]); from vlib import *; import soundfile as sf
I={l.split("\t")[0]:l.rstrip("\n").split("\t") for l in open(sys.argv[2])}; O=sys.argv[4]; os.makedirs(O,exist_ok=True)
for l in open(sys.argv[3]):
    id_,c,sp,rev,den,st,ln=l.split()[:7]; sp,st,ln,rev,den=float(sp),float(st),float(ln),int(rev),int(den); _,sr,ch,*_,p=I[id_]; sr,ch=int(sr),int(ch)
    a=max(0,st-1*sp); n=(st-a)/sp
    q=subprocess.run(["ffmpeg","-nostdin","-v","error"]+(["-f","s16le","-ar",str(sr),"-ac",str(ch)] if p.endswith(".s16") else [])+["-ss",f"{a:.4f}","-i",p,"-t",f"{(ln+n+1)*sp:.4f}","-map","0:a:0","-f","s16le","-"],capture_output=True).stdout
    x=torch.from_numpy(np.frombuffer(q[:len(q)//(2*ch)*2*ch],np.int16).copy().reshape(1,-1,ch)).float().to(D)/32768
    y=resample(pick(x,c),n=int(round(x.shape[1]/sr/sp*SR/2))*2)
    if den: y=denoise(y)
    if den==2: y=denoise(y,1.3,.03)
    y=y[:,int(n*SR):int((n+ln)*SR)]; y=y.flip(1) if rev else y; y=(y/(y.abs().quantile(.999)+1e-6)*.7).clamp(-1,1)
    sf.write(f"{O}/{id_}_{c}_x{sp:g}_{'rev' if rev else 'fwd'}_d{den}_{st:g}.wav",y[0].cpu().numpy(),SR)
