"""lexicon.py CODEDIR ITEMS.tsv WINDOWS.tsv [nrandom]: does a stretch of sound fit the spoken NATO alphabet better than other word lists?
Two letter-based CTC recognisers; best path through a free loop of the 26 code words (Viterbi). Null = many random 26-word lists of common English words with the same letter counts.
WINDOWS: id ch start seconds."""
import sys,subprocess; sys.path.insert(0,sys.argv[1]); from vlib import *; from wordfreq import top_n_list
from transformers import Wav2Vec2ForCTC,Wav2Vec2Processor
rng=np.random.default_rng(1); NR=int(sys.argv[4]) if len(sys.argv)>4 else 600
NATO="ALFA BRAVO CHARLIE DELTA ECHO FOXTROT GOLF HOTEL INDIA JULIETT KILO LIMA MIKE NOVEMBER OSCAR PAPA QUEBEC ROMEO SIERRA TANGO UNIFORM VICTOR WHISKEY XRAY YANKEE ZULU".split()
DIG="ZERO ONE TWO THREE FOUR FIVE SIX SEVEN EIGHT NINER".split()
pool={}
for w in top_n_list("en",12000):
    if w.isascii() and w.isalpha() and w.upper() not in NATO+DIG: pool.setdefault(len(w),[]).append(w.upper())
def rnd(ref): 
    o=[]
    for w in ref:
        while True:
            c=pool[len(w)][rng.integers(len(pool[len(w)]))]
            if c not in o: o.append(c); break
    return o
LEX=[NATO]+[rnd(NATO) for _ in range(NR)]
I={l.split("\t")[0]:l.rstrip("\n").split("\t") for l in open(sys.argv[2])}
def viterbi(lp,vo):
    bl=vo["<pad>"]; sep=vo["|"]; T,_=lp.shape; ns=max(sum(2*(len(w)+1) for w in L) for L in LEX); B=len(LEX)
    tok=torch.full((B,ns),bl); st=torch.zeros(B,ns,dtype=torch.bool); en=st.clone(); skip=st.clone(); ok=st.clone(); adv=st.clone()
    for b,L in enumerate(LEX):
        i=0
        for w in L:
            c=[vo[x] for x in w]+[sep]
            for k,x in enumerate(c):
                tok[b,i]=x; ok[b,i]=ok[b,i+1]=True; adv[b,i]=k>0; adv[b,i+1]=True; st[b,i]=k==0; skip[b,i]=k>0 and x!=c[k-1]
                if k==len(c)-1: en[b,i]=en[b,i+1]=True
                i+=2
    tok,st,en,skip,ok,adv=[z.to(D) for z in (tok,st,en,skip,ok,adv)]; ninf=-1e9; v=torch.full((B,ns),ninf,device=D); g=torch.zeros(B,device=D)
    for t in range(T):
        e=lp[t][tok]; p1=torch.cat([torch.full((B,1),ninf,device=D),v[:,:-1]],1); p2=torch.cat([torch.full((B,2),ninf,device=D),v[:,:-2]],1)
        ends=torch.where(en,v,ninf).max(1).values; ent=torch.maximum(ends,g)
        n=torch.maximum(v,torch.where(adv,p1,ninf)); n=torch.maximum(n,torch.where(skip,p2,ninf)); n=torch.maximum(n,torch.where(st,ent[:,None],ninf)); v=torch.where(ok,n+e,ninf); g=g+lp[t,bl]
    return torch.where(en,v,ninf).max(1).values.cpu().numpy()
ms=[]
for r in("facebook/wav2vec2-large-robust-ft-swbd-300h","facebook/wav2vec2-large-960h-lv60-self"):
    p=Wav2Vec2Processor.from_pretrained(r); ms.append((r.split("large-")[1][:10],Wav2Vec2ForCTC.from_pretrained(r).to(D).eval(),p.tokenizer.get_vocab(),p))
for l in open(sys.argv[3]):
    id_,c,st,ln=l.split()[:4]; st,ln=float(st),float(ln); _,sr,ch,*_,nm,p=I[id_]; sr,ch=int(sr),int(ch)
    q=subprocess.run(["ffmpeg","-nostdin","-v","error"]+(["-f","s16le","-ar",str(sr),"-ac",str(ch)] if p.endswith(".s16") else [])+["-ss",str(st),"-i",p,"-t",str(ln),"-map","0:a:0","-f","s16le","-"],capture_output=True).stdout
    x=torch.from_numpy(np.frombuffer(q[:len(q)//(2*ch)*2*ch],np.int16).copy().reshape(1,-1,ch)).float().to(D)/32768; tot=np.zeros(len(LEX))
    for name,m,vo,pr in ms:
        for sp in (.9,1,1.12):
            for d in (0,1):
                y=resample(pick(x,c),n=int(round(x.shape[1]/sr/sp*SR/2))*2); y=denoise(y) if d else y; y=(y-y.mean())/y.std()
                with torch.inference_mode(): lp=m(y).logits[0].float().log_softmax(-1); s=viterbi(lp,vo)
                g=lp.argmax(-1); txt=pr.batch_decode(g[None])[0]; tot+=(s-s[1:].mean())/s[1:].std(); print(f"  {name} x{sp} d{d} z={(s[0]-s[1:].mean())/s[1:].std():+.2f} rank {1+(s[1:]>s[0]).sum()}/{NR+1} | {txt[:150]}",flush=True)
    print(f"{nm[:20]} {c} {st:g}+{ln:g}: sum-z rank {1+(tot[1:]>tot[0]).sum()}/{NR+1}, mean z {tot[0]/12:+.2f}; best random mean z {tot[1:].max()/12:+.2f}",flush=True)
