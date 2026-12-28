"""Step 3d: letters that a speech program (parakeet-tdt-0.6b-v3) writes down for the video's sound, A and B, at half, normal and twice the unslowed speed, against the same sounds backwards and 19 noises of the same colour, all overloaded to two levels.
python -B speech.py WORK > speech.txt     Only the number of letters is kept; no word is claimed."""
import os,sys,logging,subprocess,numpy as np,torch; from scipy.signal import resample_poly; from scipy.fft import rfft,irfft; logging.disable(logging.WARNING); torch.cuda.set_per_process_memory_fraction(.18)
import soundfile as sf, nemo.collections.asr as N
W=sys.argv[1]+"/"; P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/"; A=np.load(W+"A.npy")[84272:3293712].astype("f4"); B=np.load(W+"B.npy")[:7776952].astype("f4"); r=np.load(W+"r.npy")[:7776952].astype("f4"); g=np.random.default_rng(7); two=lambda x:np.where(x>=0,1,-1).astype("f4")
v=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",P+"analysis/voice-page/full-reading.mp3","-ac","1","-ar","48000","-f","f32le","-"],capture_output=True).stdout,"f4")
m=N.models.ASRModel.from_pretrained("nvidia/parakeet-tdt-0.6b-v3",map_location="cpu").cuda().eval(); from omegaconf import open_dict; c=m.cfg.decoding; exec("with open_dict(c): c.greedy.use_cuda_graph_decoder=False"); m.change_decoding_strategy(c,verbose=False); D=W+"asr/"; os.makedirs(D,exist_ok=True)
def noise(x):
    q=1<<20; p=np.sqrt(np.mean([np.abs(rfft(x[i:i+q]))**2 for i in range(0,len(x)-q+1,q)],0)); return two(np.concatenate([irfft(p*np.exp(2j*np.pi*g.random(len(p))),q) for _ in range(-(-len(x)//q))])[:len(x)])
def letters(x):
    F=[]
    for nm,u,d in (("h",3,2),("1",1,3),("2",1,6)):       # 48,000 -> 16,000 at half, normal and twice the speed
        y=resample_poly(x,u,d)
        for i in range(0,len(y)-16000,160000): f=D+"%s%d.wav"%(nm,i); sf.write(f,y[i:i+160000]*.3,16000); F.append(f)
    return sum(sum(c.isalpha() for c in (h.text if hasattr(h,"text") else h)) for h in m.transcribe(F,batch_size=4,verbose=False))
print("control: the voice's full reading, overloaded to two levels: %d letters; backwards %d"%(letters(two(v)),letters(two(v)[::-1].copy())),flush=True)
for nm,x in (("sum as in the video",r/2),("sound A",A),("sound B",B)):
    f=letters(x); b=letters(x[::-1].copy()); q=[letters(noise(x)) for _ in range(19)]; print("%s: %d letters; backwards %d; 19 noises %d to %d; %s"%(nm,f,b,min(q),max(q),"OVER all 20" if f>max(q+[b]) else "not over"),flush=True)
