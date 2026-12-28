"""voice.py LIBDIR ONNX PROJECT : question 4. Speaker embeddings (WeSpeaker ResNet293, 4 s pieces) of CREM, the letter voice, BROAD 0 and LONE; pitch by autocorrelation; loudness dips."""
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),sys.argv[1]]
import numpy as np,torch,torchaudio,onnxruntime as ort,librosa
from emit import sound,treat
o=ort.SessionOptions(); o.intra_op_num_threads=2; s=ort.InferenceSession(sys.argv[2],o); P=sys.argv[3]
def emb(z):
    f=torchaudio.compliance.kaldi.fbank(z[None]*32768,num_mel_bins=80,frame_length=25,frame_shift=10,sample_frequency=16000,window_type="hamming"); f=f-f.mean(0); e=s.run(None,{s.get_inputs()[0].name:f[None].numpy()})[0][0]; return e/np.linalg.norm(e)
O=P+"/one-offs/second-channel/"; X={}
c=sound(O+"CREM-XCDr5WjuMbw.webm",0,42)
for d in(0,1):
    X[f"CREM d{d}"]=treat(c,"mix",1,"flat",d)[int(2.3*16000):int(40.7*16000)]
    X[f"BROAD d{d}"]=treat(sound(P+"/archive-org/unfavorablesemicircle_201912/youtube2/♐BROAD 0-pyxlwyGrvPI.webm",440,40),"mix",1,"flat",d)
    X[f"LONE d{d}"]=treat(sound(O+"LONE-k_HC_6gdnxk.webm",8,12),"mix",1,"flat",d)
v=torch.from_numpy(np.load(P+"/analysis/voice-hunt/inputs/voice-reading-16k.npy").astype(np.float32)).reshape(-1); v=v/v.abs().max(); X["letter voice"]=v[:16000*72]
E={k:np.array([emb(z[i:i+64000]) for i in range(0,len(z)-63999,64000)]) for k,z in X.items()}
print("mean likeness (cosine) between 4-second pieces; on the diagonal, between different pieces of the same recording"); K=list(E); print(" "*14+" ".join(f"{k:>12s}" for k in K))
for a in K:
    r=[]
    for b in K:
        m=E[a]@E[b].T; r.append(m[~np.eye(len(m),dtype=bool)].mean() if a==b else m.mean())
    print(f"{a:14s}"+" ".join(f"{q:12.2f}" for q in r))
m=E["CREM d0"]@E["CREM d0"].T; print("CREM d0, piece against piece"); print(np.round(m,2))
for k in("CREM d0","CREM d1","letter voice"):
    z=X[k].numpy(); f0,vf,vp=librosa.pyin(z,fmin=60,fmax=400,sr=16000); f=f0[vf]; print(f"pitch of {k}: voiced {vf.mean():.2f} of frames, percentiles 10/50/90: {np.round(np.nanpercentile(f,[10,50,90]),0) if len(f) else '-'}")
