"""emit.py SOUNDFILE START SECONDS OUT.npz : letter probabilities of two wav2vec2 models over the 90 treatments of analysis/voice-hunt/variants.py, on the processor.
Same formulas as variants.py and vlib.py, which need a graphics card. Output: A, B = mean probability per 20 ms of the original sound."""
import sys,subprocess,json,os,glob,numpy as np,torch
torch.set_num_threads(3); SR=16000; HW=torch.hann_window(512)
def resample(a,n,lo=60.):
    a=a-a.mean(1,keepdim=True); F=torch.fft.rfft(a); k=min(F.shape[1],n//2+1); G=torch.zeros(a.shape[0],n//2+1,dtype=F.dtype); G[:,:k]=F[:,:k]
    f=torch.fft.rfftfreq(n,1/SR); G*=torch.sigmoid((f-lo)/8); return torch.fft.irfft(G,n)
def denoise(y,beta=1.6,floor=.06):
    Z=torch.stft(y,512,128,window=HW,return_complex=True); m=Z.abs(); q=m.median(2,keepdim=True).values
    s=torch.nn.functional.avg_pool2d(m[:,None],(3,5),1,(1,2),count_include_pad=False)[:,0]
    return torch.istft(Z*(1-beta*q/(s+1e-9)).clamp(floor,1),512,128,window=HW,length=y.shape[1])
def eq(y,k):
    F=torch.fft.rfft(y); f=torch.fft.rfftfreq(y.shape[1],1/SR)
    if k=="flat": return y
    if k=="hp300": g=torch.sigmoid((f-300)/30)
    if k=="lowcut": g=(f/800).clamp(max=1)
    if k=="tel": g=torch.sigmoid((f-300)/30)*torch.sigmoid((3400-f)/60)
    if k=="white":
        a=F.abs()[:,None]; w=int(300*y.shape[1]/SR)//2*2+1; m=torch.nn.functional.avg_pool1d(a,w,1,w//2,count_include_pad=False)[:,0]; g=1/(m+m.max()*.02)
    return torch.fft.irfft(F*g,y.shape[1])
def sound(path,st,ln,rate=44100):
    q=subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(st),"-i",path,"-t",str(ln),"-map","0:a:0","-ac","2","-ar",str(rate),"-f","s16le","-"],capture_output=True).stdout
    return torch.from_numpy(np.frombuffer(q[:len(q)//4*4],np.int16).copy().reshape(-1,2)).float()/32768
def treat(x,c,sp,k,d,rate=44100):
    y={"mix":x[:,0]+x[:,1],"left":x[:,0],"right":x[:,1]}[c][None]; y=resample(y,int(round(x.shape[0]/rate/sp*SR/2))*2); z=eq(y,k); z=denoise(z) if d else z
    return (z/(z.abs().quantile(.999) if z.shape[1]<16e6 else z.abs().max()).clamp_min(1e-6)*.7).clamp(-1,1)[0]
def models():
    from transformers import Wav2Vec2ForCTC
    for n,m in(("A","facebook/wav2vec2-large-960h-lv60-self"),("B","facebook/wav2vec2-large-robust-ft-swbd-300h")):
        r=os.path.expanduser("~/.cache/huggingface/hub/models--"+m.replace("/","--")+"/snapshots/"); vo=json.load(open(glob.glob(r+"*/vocab.json")[0]))
        d=os.path.dirname(sorted(glob.glob(r+"*/model.safetensors"))[0]); cfg=glob.glob(r+"*/config.json")[0]
        from transformers import Wav2Vec2Config
        yield n,Wav2Vec2ForCTC.from_pretrained(d,config=Wav2Vec2Config.from_json_file(cfg)).eval().to(torch.bfloat16),vo
if __name__=="__main__":
    p,st,ln,o=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; x=sound(p,st,ln); T=int(ln*50); out={}
    for n,m,vo in models():
        order=[vo["<pad>"],vo["|"]]+[vo[c] for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ"]; acc=np.zeros((T,28)); k=0
        for c in("mix","left","right"):
            for sp in(.9,1,1.12):
                for e in("flat","hp300","lowcut","tel","white"):
                    for d in(0,1):
                        z=treat(x,c,sp,e,d); z=torch.nn.functional.pad(z,(6400,6400)); z=(z-z.mean())/(z.std()+1e-7)
                        with torch.inference_mode(): P=m(z[None].bfloat16()).logits.float().softmax(-1)[0][:,order].numpy()
                        t=(np.arange(len(P))*.02+.0125-.4)*sp; g=(np.arange(T)+.5)*.02      # centre of each output frame, in seconds of the original sound
                        acc+=np.stack([np.interp(g,t,P[:,j]) for j in range(28)],1); k+=1
            print(n,c,k,flush=True)
        out[n]=(acc/k).astype(np.float32); del m
    np.savez(o,**out)
