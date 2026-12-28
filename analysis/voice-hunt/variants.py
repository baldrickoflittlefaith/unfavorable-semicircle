"""variants.py CODEDIR ITEMS.tsv OUTDIR id ch start seconds: one source stretch in many treatments (speed .8-1.25 x equaliser x noise reduction), 16 kHz wavs with .4 s of silence around, for recogniser voting"""
import sys,os; sys.path.insert(0,sys.argv[1]); from vlib import *; import soundfile as sf,subprocess
I={l.split("\t")[0]:l.rstrip("\n").split("\t") for l in open(sys.argv[2])}; O,id_,c=sys.argv[3:6]; st,ln=map(float,sys.argv[6:8]); os.makedirs(O,exist_ok=True); _,sr,ch,*_,p=I[id_]; sr,ch=int(sr),int(ch)
q=subprocess.run(["ffmpeg","-nostdin","-v","error"]+(["-f","s16le","-ar",str(sr),"-ac",str(ch)] if p.endswith(".s16") else [])+["-ss",str(st),"-i",p,"-t",str(ln),"-map","0:a:0","-f","s16le","-"],capture_output=True).stdout
x=torch.from_numpy(np.frombuffer(q[:len(q)//(2*ch)*2*ch],np.int16).copy().reshape(1,-1,ch)).float().to(D)/32768
SPS=[float(v) for v in sys.argv[8].split(",")] if len(sys.argv)>8 else (.8,.9,1,1.12,1.25)
def eq(y,k):
    F=torch.fft.rfft(y); f=torch.fft.rfftfreq(y.shape[1],1/SR).to(D)
    if k=="flat": return y
    if k=="hp300": g=torch.sigmoid((f-300)/30)
    if k=="lowcut": g=(f/800).clamp(max=1)
    if k=="tel": g=torch.sigmoid((f-300)/30)*torch.sigmoid((3400-f)/60)
    if k=="white":
        a=F.abs()[:,None]; w=int(300*y.shape[1]/SR)//2*2+1; m=torch.nn.functional.avg_pool1d(a,w,1,w//2,count_include_pad=False)[:,0]; g=1/(m+m.max()*.02)
    return torch.fft.irfft(F*g,y.shape[1])
for sp in SPS:
    y=resample(pick(x,c),n=int(round(x.shape[1]/sr/sp*SR/2))*2)
    for k in ("flat","hp300","lowcut","tel","white"):
        for d in (0,1):
            z=eq(y,k); z=denoise(z) if d else z; z=(z/(z.abs().quantile(.999)+1e-6)*.7).clamp(-1,1)[0].cpu().numpy(); sf.write(f"{O}/{id_}_{c}_{st:g}_s{sp:g}_{k}_d{d}.wav",np.pad(z,6400),SR)
