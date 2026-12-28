"""voices.py VERSEDIR JOB : the scores of CHECKS.txt. JOB = crem, crem2, crem3, rapid, broad, zufcho or redloc. Run from the project folder. Needs a graphics card (about 6 GB)."""
import sys,os,glob,itertools,time,numpy as np,torch
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","crem"))
from emit import sound,treat
from score import L,verse,stretches,norm
from transformers import WhisperForConditionalGeneration,WhisperProcessor
torch.set_num_threads(2); D="cuda"; torch.cuda.set_per_process_memory_fraction(.6)
N="openai/whisper-large-v3"; pr=WhisperProcessor.from_pretrained(N); m=WhisperForConditionalGeneration.from_pretrained(N,dtype=torch.bfloat16).eval().to(D); tk=pr.tokenizer
pre=tk.convert_tokens_to_ids(["<|startoftranscript|>","<|en|>","<|transcribe|>","<|notimestamps|>"]); eos=tk.eos_token_id
L=[x.replace("TOMMOROW","TOMORROW") for x in L]; TR=[(s,e,d) for s in(1,1.12) for e in("flat","lowcut") for d in(0,1)]
S="one-offs/second-channel/"; BR="archive-org/unfavorablesemicircle_201912/youtube2/♐BROAD 0-pyxlwyGrvPI.webm"
FILES=dict(crem=S+"CREM-XCDr5WjuMbw.webm",rapid=S+"♐RAPID-kvNPLt9dp_8.webm",broad=BR,zufcho=S+"ZUFCHO-VVUJIxHRHUU.webm",redloc=S+"REDLOC-xYmtkMeqjxk.webm",harvest=S+"♐HARVEST-Zi0Xvn2AeFc.webm")
def snd(k,a,n): x=sound(FILES[k],a,n); assert len(x)>.95*n*44100,(k,len(x)/44100); return x
def encode(x,ch,rate):
    """one piece of sound, 8 treatments -> what the decoder needs of each"""
    Z=[np.pad(treat(x,ch,s,e,d,rate).numpy(),6400) for s,e,d in TR]; assert max(map(len,Z))<=480000
    h=m.model.encoder(pr(Z,sampling_rate=16000,return_tensors="pt").input_features.to(D).bfloat16()).last_hidden_state
    return [h[i:i+1].clone() for i in range(len(TR))]
KV=[None]
def shared(a,li):
    """the attention to the sound, for many texts on one sound: same sum as Whisper's own, without copying the sound for every text"""
    def f(hidden_states,**_):
        n,w,d=hidden_states.shape; k,v=KV[0][li]; q=a.q_proj(hidden_states).reshape(1,n*w,a.num_heads,-1).transpose(1,2)
        return a.out_proj(torch.nn.functional.scaled_dot_product_attention(q,k,v).transpose(1,2).reshape(n,w,d)),None
    return f
OWN=[l.encoder_attn.forward for l in m.model.decoder.layers]
def cross(h): return [(l.keys,l.values) for l in m.model.decoder(input_ids=torch.tensor([[pre[0]]],device=D),encoder_hidden_states=h,use_cache=True).past_key_values.cross_attention_cache.layers]
def toks(texts): return [pre+tk(" "+t.lower(),add_special_tokens=False).input_ids+[eos] for t in texts]
def logp(X,Q):
    """log p of every text on one piece, mean of the treatments"""
    o=sorted(range(len(Q)),key=lambda i:len(Q[i])); R=np.zeros((len(X),len(Q)))
    B=max(8,min(256,12000//max(map(len,Q))))
    for k,h in enumerate(X):
        for l,f in zip(m.model.decoder.layers,OWN): l.encoder_attn.forward=f
        KV[0]=cross(h)
        for li,l in enumerate(m.model.decoder.layers): l.encoder_attn.forward=shared(l.encoder_attn,li)
        for i in range(0,len(o),B):
            q=[Q[j] for j in o[i:i+B]]; n=len(q); w=max(map(len,q)); I=torch.tensor([a+[eos]*(w-len(a)) for a in q],device=D)
            z=m.model.decoder(input_ids=I[:,:-1],encoder_hidden_states=h.expand(n,-1,-1),use_cache=False).last_hidden_state[:,3:]
            lp=torch.cat([m.proj_out(y).float().log_softmax(-1).gather(2,t[...,None])[...,0] for y,t in zip(z.split(32),I[:,4:].split(32))])      # the poem's words; the end mark is masked out, as in whisper_score.py
            M=torch.tensor([[j<len(a)-5 for j in range(w-4)] for a in q],device=D); R[k,o[i:i+B]]=(lp*M).sum(1).cpu().numpy()
    return R.mean(0)
class Bench:
    """one sound and one comparison; keeps the encoded pieces"""
    def __init__(s,x,comp,ch="mix",rate=44100): s.x,s.c,s.ch,s.rate=x,comp,ch,rate; s.k={}
    def pieces(s,w,hop):
        if (w,hop) not in s.k:
            r=s.rate; T=len(s.x)/r; w2=min(w,T); st=[0.] if w2>=T-.3 else list(np.arange(0,T-w2+.01,hop))
            if st[-1]+w2<T-.3: st.append(T-w2)
            C=len(s.c)/44100; cs=np.linspace(0,C-w2,3)
            s.k[w,hop]=(st,w2,[encode(s.x[int(a*r):int((a+w2)*r)],s.ch,r) for a in st],[encode(s.c[int(a*44100):int((a+w2)*44100)],"mix",44100) for a in cs])
        return s.k[w,hop]
    def score(s,texts,wins,memo=None):
        """best over windows of log p here - log p on the comparison; and where the first text did best"""
        Q=toks(texts); best=np.full(len(Q),-1e9); at=None
        for w,hop in wins:
            st,w2,P,C=s.pieces(w,hop); c=np.mean([logp(z,Q) for z in C],0)
            for a,z in zip(st,P):
                d=(memo[w,a] if memo is not None and (w,a) in memo else logp(z,Q))
                if memo is not None: memo[w,a]=d
                d=d-c
                if d[0]>best[0]: at=(a,a+w2)
                best=np.maximum(best,d)
        return best,at
ONE=[(5,2.5),(8,4)]; BLOCK=[(16,4),(28,4)]
def wrong(ls,rng,k=100):
    P=set(); n=len(ls); words=[x.split() for x in ls]
    if n>1:
        alls=[p for p in itertools.permutations(range(n)) if p!=tuple(range(n))] if n<8 else None
        P={" ".join(ls[i] for i in p) for p in ([alls[i] for i in rng.permutation(len(alls))[:k]])}
    if n==1: k=min(k,len(set(itertools.permutations(words[0])))-1)      # a five-word line with "the" twice has only 59 other orders
    while len(P)<k:
        t=" ".join(" ".join(w[i] for i in rng.permutation(len(w))) for w in words)
        if t!=" ".join(ls): P.add(t)
    return sorted(P)
def test(name,ls,b1,b2,V,wins,seed,t0=0,rate=1):
    rng=np.random.default_rng([seed,len(ls),sum(map(ord,name))]); real=" ".join(ls); T=[real]+wrong(ls,rng)+stretches(V,len(real),100,rng,2)
    s,at=b1.score(T,wins); o,v=s[1:-100],s[-100:]; ok=(s[1:]<s[0]).all()
    print(f"{name:14s} score {s[0]:6.1f} at {t0+at[0]*rate:.1f}-{t0+at[1]*rate:.1f} s | wrong orders: middle {np.median(o):6.1f} best {o.max():6.1f}, as good {(o>=s[0]).sum():3d} | other verse: middle {np.median(v):6.1f} best {v.max():6.1f}, as good {(v>=s[0]).sum():3d} | round 1 {'PASS' if ok else 'no'}",flush=True)
    if not ok or b2 is None: return ok
    F=[real]+stretches(V,len(real),1000,rng,2); r=[]; memo={}
    for lab,b in(("first comparison",b1),("second comparison",b2)):
        s,_=b.score(F,wins,memo); r.append((s[1:]>=s[0]).sum()); print(f"      round 2, {lab}: score {s[0]:.1f}, best verse {s[1:].max():.1f}, as good {r[-1]} of 1000",flush=True)
    print(f"      round 2 {'PASS' if max(r)<=1 else 'no'}",flush=True); return max(r)<=1
@torch.inference_mode()
def main():
    V=verse(sys.argv[1]); job=sys.argv[2]; H=snd("harvest",16930,67); B2=snd("broad",440,42); R2=snd("rapid",5,42); nm=lambda a,b: f"lines {a}-{b}" if a!=b else f"line {a}"; t=time.time()
    lines=lambda a,b: L[a-1:b]
    if job=="crem":
        x=snd("crem",0,42); f=lambda a,b: (Bench(x[int(a*44100):int(b*44100)],H),Bench(x[int(a*44100):int(b*44100)],B2))
        a,b=f(19.5,40.7); test("C1 lines 6-11",lines(6,11),a,b,V,[(28,4)],1,19.5); a,b=f(26.5,40.7); test("C2 lines 8-11",lines(8,11),a,b,V,[(28,4)],1,26.5)
        a,b=f(0,42)
        for n in(8,9,10,11): test("C3 "+nm(n,n),lines(n,n),a,b,V,ONE,1)
    if job=="crem2":
        x=snd("crem",0,42); a,b=(Bench(x,c) for c in(H,B2))
        for n in(8,9,10): test("C6 "+nm(n,n+1),lines(n,n+1),a,b,V,BLOCK,1)
        test("C4 lines 8-11",lines(8,11),a,b,V,BLOCK,1); test("C5 lines 12-18",lines(12,18),a,b,V,BLOCK,1)
        for n in(12,13): test("C5 "+nm(n,n),lines(n,n),a,b,V,ONE,1)
    if job=="crem3":
        x=snd("crem",0,42); a,b=(Bench(x,c) for c in(H,B2))
        for n in(*range(14,19),*range(1,8)): test("C5 "+nm(n,n),lines(n,n),a,b,V,ONE,1)
    if job=="rapid":
        a,b=(Bench(snd("rapid",0,52),c) for c in(H,B2))
        for p,q in((12,18),(12,14),(15,18),(1,5),(6,11)): test(nm(p,q),lines(p,q),a,b,V,BLOCK,2)
        for n in range(12,18): test(nm(n,n+1),lines(n,n+1),a,b,V,BLOCK,2)
        for n in range(1,19): test(nm(n,n),lines(n,n),a,b,V,ONE,2)
    if job=="broad":
        for s,e in((447,463),(615,626),(2960,2974)):
            print(f"-- BROAD {s}-{e} s"); a,b=(Bench(snd("broad",s,e-s),c) for c in(H,R2))
            for n in range(1,19): test(nm(n,n),lines(n,n),a,b,V,ONE,s,s)
            for n in range(1,18): test(nm(n,n+1),lines(n,n+1),a,b,V,BLOCK,s,s)
    if job=="zufcho":
        a,b=(Bench(snd("zufcho",0,3.8),c,"left") for c in(H,B2))
        for n in range(1,19): test(nm(n,n),lines(n,n),a,b,V,ONE[1:],4)
    if job=="redloc":
        a,b=(Bench(snd("redloc",123,10),c,"mix",22050) for c in(H,B2))
        for n in(12,*range(1,12),*range(13,19)): test(nm(n,n),lines(n,n),a,b,V,ONE,5,123,.5)
    print(f"{job}: {time.time()-t:.0f} s")
if __name__=="__main__": main()
