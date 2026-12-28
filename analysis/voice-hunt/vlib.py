"""Shared code: windows at any speed/direction/channel, noise reduction, silero-vad and AST scoring on the GPU."""
import torch,numpy as np,json,glob,os
torch.cuda.set_per_process_memory_fraction(.42); torch.backends.cuda.cufft_plan_cache[0].max_size=6
D="cuda"; SR=16000; WIN=10.0; PAD=1.0; N=int(WIN*SR); NP=int((WIN+2*PAD)*SR)
CH=("mix","left","right","diff")
def load(pcm,ch):
    x=np.memmap(pcm,np.int16,"r"); return x[:len(x)//ch*ch].reshape(-1,ch)
def channels(x,want):
    """mono or identical channels -> mix only"""
    if x.shape[1]==1: return ["mix"]
    n=len(x); k=max(1,n//200)
    same=all(np.abs(x[i:i+2000,0].astype(int)-x[i:i+2000,1]).max(initial=0)<=2 for i in range(0,n,k)); return ["mix"] if same else list(want)
def pick(a,c):
    """a: (batch, samples, ch) float tensor"""
    if a.shape[2]==1: return a[...,0]
    return {"mix":a[...,0]+a[...,1],"left":a[...,0],"right":a[...,1],"diff":a[...,0]-a[...,1]}[c]
def grab(x,sr,starts,speed):
    """source segments for windows whose 10 s of output starts at source second `starts`; includes 1 s (output) of margin each side"""
    L=int(round((WIN+2*PAD)*speed*sr)); out=np.zeros((len(starts),L,x.shape[1]),np.int16)
    for i,s in enumerate(starts):
        a=int(round((s-PAD*speed)*sr)); b=a+L; u,v=max(a,0),min(b,len(x))
        if v>u: out[i,u-a:v-a]=x[u:v]
    return torch.from_numpy(out).to(D).float()/32768
def resample(a,n=NP,lo=60.):
    """FFT resample to n samples = 12 s at 16 kHz; high-pass at `lo` Hz of the output"""
    a=a-a.mean(1,keepdim=True); F=torch.fft.rfft(a); k=min(F.shape[1],n//2+1); G=torch.zeros(a.shape[0],n//2+1,dtype=F.dtype,device=a.device); G[:,:k]=F[:,:k]
    f=torch.fft.rfftfreq(n,1/SR).to(a.device); G*=torch.sigmoid((f-lo)/8); return torch.fft.irfft(G,n)
HW=torch.hann_window(512).to(D)
def denoise(y,beta=1.6,floor=.06):
    """spectral subtraction against the window's own median spectrum; removes steady hiss, hum and buzz"""
    Z=torch.stft(y,512,128,window=HW,return_complex=True); m=Z.abs(); q=m.median(2,keepdim=True).values
    s=torch.nn.functional.avg_pool2d(m[:,None],(3,5),1,(1,2),count_include_pad=False)[:,0]
    g=(1-beta*q/(s+1e-9)).clamp(floor,1); return torch.istft(Z*g,512,128,window=HW,length=y.shape[1])
def norm(y):
    r=y.pow(2).mean(1,keepdim=True).sqrt(); y=y/(r+1e-7)*.08; return torch.tanh(y),r[:,0]
def core(y): return y[:,int(PAD*SR):int(PAD*SR)+N]
class AST:
    def __init__(s):
        from transformers import ASTForAudioClassification
        s.m=ASTForAudioClassification.from_pretrained("MIT/ast-finetuned-audioset-10-10-0.4593").to(D).half().eval(); s.lab=[s.m.config.id2label[i] for i in range(527)]
        from transformers.audio_utils import mel_filter_bank
        s.fb=torch.tensor(mel_filter_bank(257,128,20,8000,16000,norm=None,mel_scale="kaldi",triangularize_in_mel_space=True),dtype=torch.float32,device=D)
        s.w=torch.hann_window(400,periodic=False).to(D)
    @torch.inference_mode()
    def __call__(s,y):
        y=y-y.mean(1,keepdim=True); f=y.unfold(1,400,160); f=f-f.mean(2,keepdim=True); f=torch.cat([f[...,:1]*(1-.97),f[...,1:]-.97*f[...,:-1]],2)*s.w
        m=torch.fft.rfft(f,512).abs()**2@s.fb; m=(m.clamp_min(1.1920929e-07)).log(); m=torch.nn.functional.pad(m,(0,0,0,1024-m.shape[1])); m=(m+4.2677393)/(4.5689974*2)
        return s.m(input_values=m.half()).logits.float()
class VAD:
    def __init__(s):
        from silero_vad import load_silero_vad
        s.m=load_silero_vad().to(D)
    @torch.inference_mode()
    def __call__(s,y):
        s.m.reset_states(); P=[]
        for i in range(0,y.shape[1]-511,512): P.append(s.m(y[:,i:i+512],SR).reshape(-1))
        return torch.stack(P,1)
