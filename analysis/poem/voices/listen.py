"""listen.py : Whisper large-v3 left to write what it hears, on RAPID and on the HARVEST comparison. Weak evidence: it writes English whether or not there is any. Run from the project folder."""
import sys,os; sys.argv=[sys.argv[0],"-","-"]; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from voices import *
import collections,re
@torch.inference_mode()
def hear(k,a,n,ch="mix"):
    x=snd(k,a,n); T=n; print(f"== {k} {a}-{a+n} s"); C=collections.Counter(); W=collections.Counter(); tot=0
    for sp in(.5,.7,.85,1,1.12,1.3,1.6,2):
        ln=min(T,28*sp); st=[0.] if ln>=T-.3 else list(np.arange(0,T-ln+.01,ln/2))
        for e in("flat","hp300","lowcut","tel","white"):
            for d in(0,1):
                Z=[np.pad(treat(x[int(s*44100):int((s+ln)*44100)],ch,sp,e,d).numpy(),6400) for s in st]
                g=m.generate(pr(Z,sampling_rate=16000,return_tensors="pt").input_features.to(D).bfloat16(),language="en",task="transcribe",return_timestamps=False,max_new_tokens=120,do_sample=False)
                for s,t in zip(st,tk.batch_decode(g,skip_special_tokens=True)):
                    t=t.strip(); tot+=1; C[t.lower()]+=1; W.update(set(re.findall("[a-z']+",t.lower()))); print(f"{sp}\t{e}\t{d}\t{a+s:.1f}\t{t[:200]}",flush=True)
    print(f"-- {tot} tries. Commonest: "+"; ".join(f"{t[:60]} ({c})" for t,c in C.most_common(12))); print("-- words, by how many tries hold them: "+", ".join(f"{w} {c}" for w,c in W.most_common(50)))
hear("rapid",0,52); hear("harvest",16930,52)
