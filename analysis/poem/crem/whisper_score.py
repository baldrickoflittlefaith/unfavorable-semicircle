"""whisper_score.py CREM.webm BROAD.webm VERSEDIR SPLIT END : test 5 of CHECKS.txt. SPLIT = second where line 6 starts, END = where line 11 ends (from score.txt)"""
import sys,os,glob,numpy as np,torch
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from emit import sound,treat
from score import L,verse,stretches
from transformers import WhisperForConditionalGeneration,WhisperProcessor,DynamicCache,EncoderDecoderCache
torch.set_num_threads(3); N="openai/whisper-large-v3"; pr=WhisperProcessor.from_pretrained(N); m=WhisperForConditionalGeneration.from_pretrained(N,dtype=torch.bfloat16).eval(); tk=pr.tokenizer
pre=tk.convert_tokens_to_ids(["<|startoftranscript|>","<|en|>","<|transcribe|>","<|notimestamps|>"]); eos=tk.eos_token_id
crem=sound(sys.argv[1],0,42); broad=sound(sys.argv[2],440,42); V=verse(sys.argv[3]); sp,en=float(sys.argv[4]),float(sys.argv[5]); rng=np.random.default_rng(5)
def cross(h):
    """the sound's keys and values, worked out once and shared by every text"""
    return [(l.keys,l.values) for l in m.model.decoder(input_ids=torch.tensor([[pre[0]]]),encoder_hidden_states=h,use_cache=True).past_key_values.cross_attention_cache.layers]
def logp(h,kv,I):
    c=DynamicCache(); n=len(I)
    for i,(k,v) in enumerate(kv): c.update(k[:,:,:1],v[:,:,:1],i); c.layers[i].keys=k.expand(n,-1,-1,-1); c.layers[i].values=v.expand(n,-1,-1,-1)      # no copy
    d=m.model.decoder(input_ids=I[:,:-1],encoder_hidden_states=h.expand(n,-1,-1),past_key_values=EncoderDecoderCache(DynamicCache(),c),use_cache=True).last_hidden_state
    return m.proj_out(d).float().log_softmax(-1).gather(2,I[:,1:,None])[...,0]
def scores(x,texts,each=False):
    tot=np.zeros((8,len(texts))); k=0
    for s in(1,1.12):
        for e in("flat","lowcut"):
            for d in(0,1):
                z=np.pad(treat(x,"mix",s,e,d).numpy(),6400); f=pr(z,sampling_rate=16000,return_tensors="pt").input_features.bfloat16()
                with torch.inference_mode():
                    h=m.model.encoder(f).last_hidden_state; kv=cross(h)
                    for i in range(0,len(texts),8):
                        q=[pre+tk(" "+t,add_special_tokens=False).input_ids+[eos] for t in texts[i:i+8]]; w=max(map(len,q)); I=torch.tensor([a+[eos]*(w-len(a)) for a in q])
                        lp=logp(h,kv,I)
                        for j,a in enumerate(q): tot[k,i+j]=lp[j,3:len(a)-1].sum().item()
                k+=1
    return tot if each else tot.mean(0)
if __name__=="__main__":
  for nm,ls,a,b in(("lines 1-5",L[:5],0.,sp),("lines 6-11",L[5:11],sp,en)):
      real=" ".join(ls).lower(); P=set()
      while len(P)<100:
          p=tuple(rng.permutation(len(ls)))
          if p!=tuple(range(len(ls))): P.add(p)
      T=[real]+[" ".join(ls[i] for i in p).lower() for p in sorted(P)]+[t.lower() for t in stretches(V,len(real),100,rng,2)]
      u=slice(int(a*44100),int(b*44100)); c=scores(crem[u],T); g=scores(broad[:u.stop-u.start],T); s=c-g
      print(f"{nm}, {a:.1f}-{b:.1f} s: log p on CREM {c[0]:.1f}, on BROAD {g[0]:.1f}, difference {s[0]:.1f}")
      for n,r in(("wrong orders",slice(1,101)),("other verse",slice(101,201))): print(f"   {n}: difference mean {s[r].mean():.1f} sd {s[r].std():.1f} best {s[r].max():.1f}, as good or better {(s[r]>=s[0]).sum()} of 100 | on CREM alone: best {c[r].max():.1f}, as good or better {(c[r]>=c[0]).sum()}",flush=True)
