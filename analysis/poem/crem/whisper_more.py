"""whisper_more.py CREM.webm BROAD.webm VERSEDIR SPLIT END HALVES : test 6, readings 2 and times 2 of CHECKS.txt. HALVES = 1, 2 or 12; 12t gives the times alone"""
from __future__ import annotations
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from whisper_score import *
import whisper_score as W
from transformers.models.whisper.generation_whisper import _dynamic_time_warping,_median_filter
READ=[("THE TIDE OF","THE TIME OF"),("IN A DROP","IN A DRIP"),("GENERATE CLOUDS","GENERATE CROWDS"),("CLOUDS A STORM","CLOUDS THE STORM"),("CLOUDS A STORM","CLOUDS STORM"),("A MESSAGE","A MASSAGE"),("A MESSAGE","A PASSAGE"),("A MESSAGE","A SAUSAGE"),
 ("IS A MESSAGE","AS A MESSAGE"),("FRIGHTENED","ENLIGHTENED"),("DISTILLED","INSTILLED"),("DISTILLED","STILL"),("WHILE TRUTH IS","WHILE THE TRUTH IS"),("WHILE TRUTH IS","THE TRUTH IS"),("A SYNCHRONIZED SYSTEM","A SECOND SYSTEM"),("OF LOST","OF LAST"),("SEEPS","SLEEPS"),("SEEPS","STEEPS"),
 ("ALLOCATED SUCH","ALLOCATED AND SUCH"),("WILL SOON ARRIVE","SOON WILL ARRIVE"),("ANCIENT WISHES","ANCIENT WITCHES"),("TO THE BLUE","TO THE THE BLUE")]
rng=np.random.default_rng(6); H=[(1,0,5,0.,sp),(2,5,11,sp,en)]
for h,p,q,a,b in H:
    if str(h) not in sys.argv[6] or "t" in sys.argv[6]: continue
    real=" ".join(L[p:q]); T=[real]; tag=[]
    for i in range(p,q):
        for s in stretches(V,len(L[i]),40,rng): T.append(" ".join(L[p:i]+[s]+L[i+1:q])); tag.append(i)
    rd=[(x,y) for x,y in READ if real.count(x)==1]; T+=[real.replace(x,y) for x,y in rd]; T=[t.lower() for t in T]
    u=slice(int(a*44100),int(b*44100)); d=scores(crem[u],T,True)-scores(broad[:u.stop-u.start],T,True); m=d.mean(0); tag=np.array(tag)
    for i in range(p,q):
        r=m[1:1+len(tag)][tag==i]; print(f"line {i+1:2d}: gain over best of 40 {m[0]-r.max():6.1f}, over middle {m[0]-np.median(r):6.1f}, as good or better {(r>=m[0]).sum()} | {L[i]}",flush=True)
    for (x,y),k in zip(rd,range(1+len(tag),len(T))):
        g=d[:,0]-d[:,k]; ok=abs(g.mean())>=3 and max((g>0).sum(),(g<0).sum())>=7; print(f"  {x:22s} against {y:22s} {g.mean():6.1f}, {(g>0).sum()} of 8 for FEND's reading: {'settled' if ok else 'not settled'}",flush=True)
m=W.m; m.set_attn_implementation("eager"); ah=m.generation_config.alignment_heads
for h,p,q,a,b in H:
    if str(h) not in sys.argv[6]: continue
    toks=[];own=[]; words=[(i,w.lower()) for i in range(p,q) for w in L[i].split(" ")]
    for n,(i,w) in enumerate(words): t=tk(" "+w,add_special_tokens=False).input_ids; toks+=t; own+=[n]*len(t)
    own=np.array(own); x=crem[int(a*44100):int(b*44100)]; R=[]
    for s in(1,1.12):
        for e in("flat","lowcut"):
            for d in(0,1):
                z=np.pad(treat(x,"mix",s,e,d).numpy(),6400); nf=int(len(z)/320); f=pr(z,sampling_rate=16000,return_tensors="pt").input_features.bfloat16()
                with torch.inference_mode(): o=m.model(input_features=f,decoder_input_ids=torch.tensor([pre+toks+[eos]]),output_attentions=True,use_cache=False)
                w=torch.stack([o.cross_attentions[l][0,k] for l,k in ah]).float()[:,:,:nf]; w=_median_filter(w,7); w=(w-w.mean(1,keepdim=True))/(w.std(1,keepdim=True)+1e-9); w=w.mean(0)[len(pre)-1:-1].numpy()
                ti,fi=_dynamic_time_warping(-w.astype(np.float64)); st=np.array([fi[ti==j][0] for j in range(len(toks))]+[fi[-1]])*.02
                R.append([[(st[np.where(own==n)[0][0]]-.4)*s+a,(st[np.where(own==n)[0][-1]+1]-.4)*s+a] for n in range(len(words))]); del o
    R=np.array(R); M=np.median(R,0); 
    for i in range(p,q):
        k=[n for n,(j,_) in enumerate(words) if j==i]; print(f"line {i+1:2d}: {M[k[0],0]:5.2f} to {M[k[-1],1]:5.2f} s | spread of start over treatments {R[:,k[0],0].min():.2f}-{R[:,k[0],0].max():.2f}, end {R[:,k[-1],1].min():.2f}-{R[:,k[-1],1].max():.2f} | "+" ".join(f"{words[n][1]}@{M[n,0]:.2f}" for n in k),flush=True)
