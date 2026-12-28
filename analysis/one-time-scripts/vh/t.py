from pathlib import Path as _Path; PROJECT = str(_Path(__file__).resolve().parents[3])
import sys,time; sys.path.insert(0,sys.argv[1]); from vlib import *
import soundfile as sf
ast=AST(); vad=VAD()
W=PROJECT + "/sources/community-wiki/docs/"
from transformers import ASTFeatureExtractor
import subprocess
for f in ["alphabet (298195-9AvXaSh8R5U).mp3","ZUFCHO_-_LEFT_CHANNEL_CLEANED.wav","DELOCK_-_RECONSTRUCTED.mp3"]:
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",W+f,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout,np.int16)[:,None]
    y=resample(pick(grab(a,16000,[0,10],1),"mix")); z,r=norm(y)
    for q in (z,norm(denoise(y))[0]):
        l=ast(core(q)); p=vad(core(q)); 
        for b in range(2):
            t=l[b].sigmoid().topk(4); print(f[:20],b,[(ast.lab[i],round(v.item(),2)) for v,i in zip(*t)],"vad",p[b].mean().item(),p[b].max().item())
y=torch.randn(256,N,device=D)*.08
torch.cuda.synchronize()
for n in (64,128,256):
    t=time.time(); [ast(y[:n]) for _ in range(4)]; torch.cuda.synchronize(); print("ast",n,4*n/(time.time()-t),"win/s")
for n in (256,1024):
    t=time.time(); vad(y[:256].repeat(n//256,1)); torch.cuda.synchronize(); print("vad",n,n/(time.time()-t),"win/s")
