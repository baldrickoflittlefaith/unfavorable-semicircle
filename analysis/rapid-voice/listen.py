"""PYTORCH -B analysis/rapid-voice/listen.py WORK SILERO.jit > analysis/rapid-voice/listen.txt    (PYTORCH: python with torch, transformers, scipy; HF_HUB_OFFLINE=1). RAPID's text is not printed."""
import sys,numpy as np,torch,difflib; from scipy.signal import resample_poly; sys.path.insert(0,"analysis/rapid-voice"); import undo as U,gains as G
from transformers import Wav2Vec2ForCTC,Wav2Vec2Processor
W=sys.argv[1]; SR=44100; torch.set_num_threads(1); K=np.load(W+"/gains.npz")["K"]; n="facebook/wav2vec2-large-960h-lv60-self"; pr=Wav2Vec2Processor.from_pretrained(n); m=Wav2Vec2ForCTC.from_pretrained(n,torch_dtype=torch.float16).cuda().eval(); vad=torch.jit.load(sys.argv[2]).eval()
@torch.inference_mode()
def hear(x):
    out=[]; sc=[]; vp=[]
    for i in range(4):
        z=resample_poly(x[i*12*SR:(i+1)*12*SR],160,441); z=(z-z.mean())/z.std(); p=m(torch.tensor(z[None],dtype=torch.float16).cuda()).logits.float().softmax(-1)[0]; q,k=p.max(-1); out+=pr.batch_decode(k[None])[0].split(); sc+=q[k!=0].tolist(); vad.reset_states(); v=torch.tensor(z/np.abs(z).max()*.9,dtype=torch.float32); vp+=[float(vad(v[j:j+512],16000)) for j in range(0,len(v)-511,512)]
    return out,(np.mean(sc) if sc else 0),np.mean(np.array(vp)>.5)
T=[l.split("\t") for l in open(W+"/list.tsv")]; T=[r[0] for r in T if r[2]=="held" and r[1]=="reading"][::2][:12]; ways=(("low part cut",U.a_cut),("learnt gains",lambda x:G.apply(x,K)))
for w,f in ways:
    R=[]
    for t in T: a=hear(np.load(f"{W}/k/{t}.npy").astype(float))[0]; b,s,v=hear(f(np.load(f"{W}/e/{t}.npy").astype(float))); R.append((sum(q.size for q in difflib.SequenceMatcher(None,a,b,autojunk=False).get_matching_blocks())/max(len(a),1),len(b)>0,s,v))
    R=np.array(R,float); print(f"known speech, {w}: text returned for {int(R[:,1].sum())} of {len(R)}, words right {R[:,0].mean():.3f}, sureness {R[:,2].mean():.2f}, detector {R[:,3].mean():.2f}",flush=True)
for w,f in ways: a=np.fromfile(W+"/rapid-webm.f32","<f4").astype(float)[SR:49*SR]; b,s,v=hear(f(a)); print(f"RAPID, {w}: text returned: {'yes' if b else 'no'}, sureness {s:.2f}, detector {v:.2f}")
