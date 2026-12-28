"""control.py WORKDIR STAGE : the measurements of CHECKS.txt, from the project folder. Stages in order: clean crem strength memory main lines times small cremtest cremwords. Results: WORKDIR/r/STAGE.json"""
import sys,os,json,time,subprocess,re,itertools,numpy as np,torch
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,os.path.join(H,"..","poem","voices"),os.path.join(H,"..","poem","crem")]
W=sys.argv[1]; STAGE=sys.argv[2]; os.makedirs(W+"/r",exist_ok=True)
def free(): return int(subprocess.run(["nvidia-smi","--query-gpu=memory.free","--format=csv,noheader,nounits"],capture_output=True,text=True).stdout)
while free()<4600: time.sleep(20)
import voices as V; torch.cuda.set_per_process_memory_fraction(.33)
from distort import *
from emit import treat
STOP=set("""a an the and or but nor so if as than then that this these those there here i me my mine we us our you your ye thee thou thy he him his she her hers it its they them their who whom whose which what when where why how
 is am are was were be been being do does did done has have had having will would shall should can could may might must of to in on at by for from with into unto upon up down out off over under through no not yet too very o oh s t d ll ve re""".split())
CR=V.S+"CREM-XCDr5WjuMbw.webm"; LINES=V.L; HALF={"lines 1-6":(LINES[:5],0.,19.5),"lines 7-12":(LINES[5:11],19.5,40.7)}      # the scripts count 18 lines
toks=lambda s: re.sub(r"[^a-z ]"," ",s.lower().replace("'","").replace("’","").replace("-"," ")).split(); cont=lambda s:[w for w in toks(s) if w not in STOP]
def lcs(a,b,eq=lambda x,y:x==y):
    D=np.zeros((len(a)+1,len(b)+1),int)
    for i in range(len(a)):
        for j in range(len(b)): D[i+1,j+1]=D[i,j]+1 if eq(a[i],b[j]) else max(D[i,j+1],D[i+1,j])
    return int(D[-1,-1])
def share(text,said): c=cont(text); return lcs(c,cont(said))/len(c)
tor=lambda x: torch.from_numpy(np.stack([x,x],1).astype(np.float32)/2)
def own():
    for l,f in zip(V.m.model.decoder.layers,V.OWN): l.encoder_attn.forward=f
@torch.inference_mode()
def heard(x):
    """what the program writes down by itself, 8 treatments"""
    own(); Z=[np.pad(treat(tor(x),"mix",s,e,d).numpy(),6400) for s,e,d in V.TR]; f=V.pr(Z,sampling_rate=16000,return_tensors="pt").input_features.to(V.D).bfloat16()
    g=V.m.generate(f,task="transcribe",language="en",max_new_tokens=120,num_beams=1,do_sample=False); return [t.strip() for t in V.tk.batch_decode(g,skip_special_tokens=True)]
def crem(a,b): return load(CR,a,b)
def cremprofile(): x=crem(1.2,40.9); h,q=loudquiet(x); return h,q,crest(x)
CASES=json.load(open(W+"/cases.json")) if os.path.exists(W+"/cases.json") else []
PACE=None
def paced(c):
    """the passage at CREM's words a second, and the factor"""
    a,b=max(0,c["a"]-.3),c["b"]+.4; f=float(np.clip((44/21.2)/(c["words"]/(b-a)),.8,1.25)); return speed(load(W+"/audio/"+c["file"],a,b),f),f,a
def R(s): return json.load(open(f"{W}/r/{s}.json"))
def save(r,s=None): json.dump(r,open(f"{W}/r/{s or STAGE}.json","w"),indent=1)
def level(i,kind,lv): return R("strength")[CASES[i]["id"]][kind]["step"][lv]
CP=None
def bad(i,kind,lv,five=False):
    global CP; CP=CP or cremprofile(); c=CASES[i]; x,f,a=paced(c); y=distort(x,kind,level(i,kind,lv),CP,i)
    return y[:int((c["starts"][5]-.05-a)/f*SR)] if five else y
HV=BD=None
def enc(x): return V.encode(tor(x),"mix",SR)
def comps(T):
    global HV; HV=load(V.FILES["harvest"],16930,16997) if HV is None else HV; return [enc(HV[int(a*SR):int((a+T)*SR)]) for a in np.linspace(0,len(HV)/SR-T,3)]
def broad(T):
    global BD; BD=load(V.FILES["broad"],440,482) if BD is None else BD; return enc(BD[:int(T*SR)])
def pool(c=None):
    P=V.verse(W+"/verse"); ban={V.norm(l) for l in c["poem"]} if c else set(); return [[l for l in B if l not in ban] for B in P]
low=lambda t:t.lower()
def steps(E):
    """level 1: first step whose share, smoothed over three, is at or below 1%; level 2: two steps stronger"""
    one=next((j for j in range(12) if np.mean(E[max(0,j-1):j+2])<=.01),11); return [one,min(11,one+2)]
def verdict(s,no,nv): o,v=s[1:1+no],s[1+no:1+no+nv]; return dict(score=float(s[0]),order_best=float(o.max()),order_mid=float(np.median(o)),order_good=int((o>=s[0]).sum()),n_order=no,verse_best=float(v.max()) if nv else None,verse_mid=float(np.median(v)) if nv else None,verse_good=int((v>=s[0]).sum()) if nv else None,leads=bool((s[1:]>=s[0]).sum()==0))
@torch.inference_mode()
def main():
    t0=time.time(); say=lambda *a:print(f"{time.time()-t0:6.0f}",*a,flush=True); f=f"{W}/r/{STAGE}.json"; r=json.load(open(f)) if STAGE in("main","lines","times","small") and os.path.exists(f) else {}      # goes on after a stop; every case has its own random seed
    if STAGE=="clean":
        for c in CASES: x,f,a=paced(c); own(); h=heard(x/np.abs(x).max()*.7); w=toks(" ".join(c["pieces"])); r[c["id"]]=dict(factor=f,share=lcs(w,toks(h[0]))/len(w),content=share(" ".join(c["pieces"]),h[0]),heard=h[0]); say(c["id"],round(f,2),round(r[c["id"]]["share"],2))
    if STAGE=="crem":
        r["measure"]=measure(crem(1.2,40.9)); r["measure_1"]=measure(crem(1.2,19.5)); r["measure_2"]=measure(crem(19.5,40.7))
        for n,(ls,a,b) in HALF.items(): h=heard(crem(a,b)); s=[share(" ".join(ls),t) for t in h]; r[n]=dict(share=float(np.mean(s)),each=s,heard=h); say(n,np.round(s,2),h)
    if STAGE=="strength":
        cp=cremprofile(); only=os.environ.get("ONLY")
        for i,c in enumerate(CASES):
            if only and only not in c["id"]: continue
            x,f,_=paced(c); r[c["id"]]={}
            for k in "AB":
                E=[]; 
                for st in range(12): E.append(float(np.mean([share(" ".join(c["pieces"]),t) for t in heard(distort(x,k,st,cp,i))])))
                pick=steps(E)
                r[c["id"]][k]=dict(shares=E,step=pick,measure=measure(distort(x,k,pick[0],cp,i))); say(c["id"],k,np.round(E,2),pick)
            save(r,"strength"+("-pilot" if only else ""))
        if only: return
    if STAGE=="memory":
        Z=[np.pad(treat(tor(load(V.FILES["harvest"],16930+k*22,16950+k*22)),"mix",1,"flat",0).numpy(),6400) for k in range(3)]; own(); f=V.pr(Z,sampling_rate=16000,return_tensors="pt").input_features.to(V.D).bfloat16()
        for n,p in [(c["id"],c["pieces"]) for c in CASES]+[("CREM lines 1-6",LINES[:5]),("CREM lines 7-12",LINES[5:11])]:
            q=V.pre+V.tk(" "+low(" ".join(p[:2])),add_special_tokens=False).input_ids; I=torch.tensor([q]*3,device=V.D); 
            for _ in range(30): I=torch.cat([I,V.m(input_features=f,decoder_input_ids=I).logits[:,-1:].argmax(-1)],1)
            g=V.tk.batch_decode(I[:,len(q):],skip_special_tokens=True); r[n]=dict(share=float(np.mean([share(" ".join(p[2:4]),t) for t in g])),goes_on=g); say(n,round(r[n]["share"],2),g[0][:80])
    if STAGE=="main":
        for i,c in enumerate(CASES):
            if c["id"] in r: continue
            rng=np.random.default_rng([1,i]); real=" ".join(c["pieces"]); T=[real]+V.wrong(c["pieces"],rng)+V.stretches(pool(c),len(real),100,rng,2); Q=V.toks(T); q=r[c["id"]]={}
            y={(k,l):bad(i,k,l) for k in "AB" for l in(0,1)}; T0=len(y["A",0])/SR; hv=np.mean([V.logp(h,Q) for h in comps(T0)],0); br=V.logp(broad(T0),Q)
            for (k,l),z in y.items(): p=V.logp(enc(z),Q); q[f"{k}{l+1}"]=dict(harvest=verdict(p-hv,100,100),broad=verdict(p-br,100,100),plain=verdict(p,100,100))
            j=(i+1)%len(CASES)
            if i<20: j=(i+1)%20      # the little-known cases among themselves
            w={k:bad(j,k,0) for k in "AB"}; hw=np.mean([V.logp(h,Q) for h in comps(len(w["A"])/SR)],0)
            for k,z in w.items(): q["wrong "+k]=verdict(V.logp(enc(z),Q)-hw,100,100)
            five=c["pieces"][:5]; O=[" ".join(p) for p in itertools.permutations(five)]; Q5=V.toks(O); y5={(k,l):bad(i,k,l,True) for k in "AB" for l in(0,1)}; h5=np.mean([V.logp(h,Q5) for h in comps(len(y5["A",0])/SR)],0)
            for (k,l),z in y5.items(): q[f"five {k}{l+1}"]=verdict(V.logp(enc(z),Q5)-h5,119,0)
            for k in "AB":
                z=bad(j,k,1,True); q["five wrong "+k]=verdict(V.logp(enc(z),Q5)-h5,119,0)
            save(r); say(c["id"]," ".join(f"{n}:{v.get('harvest',v)['order_good']}/{v.get('harvest',v)['verse_good']}" for n,v in q.items()))
    if STAGE=="lines":
        for i,c in enumerate(CASES):
            if c["id"] in r: continue
            rng=np.random.default_rng([2,i]); vp=pool(c); P=c["pieces"]; T=[" ".join(P)]; tag=[("real",-1,0)]
            put=lambda n,s:" ".join(P[:n]+[s]+P[n+1:])
            for n in range(6):
                for s in V.stretches(vp,len(P[n]),40,rng): T.append(put(n,s)); tag.append(("rival",n,0))
                if c["other"]:
                    o=c["other"][n%len(c["other"])]; T.append(put(n,o)); tag.append(("impostor",n,0))
                    for s in V.stretches(vp,len(o),40,rng): T.append(put(n,s)); tag.append(("irival",n,0))
            Q=V.toks(T); y={k:bad(i,k,0) for k in "AB"}; hv=np.mean([V.logp(h,Q) for h in comps(len(y["A"])/SR)],0); q=r[c["id"]]={}
            G=lambda k,n:[a for a,t in enumerate(tag) if t[0]==k and t[1]==n]
            for k,z in y.items():
                s=V.logp(enc(z),Q)-hv; q[k]=[dict(good=int((s[G("rival",n)]>=s[0]).sum()),gain=float(s[0]-s[G("rival",n)].max()),impostor_good=int((s[G("irival",n)]>=s[G("impostor",n)[0]]).sum()) if c["other"] else None) for n in range(6)]
            save(r); say(c["id"],{k:([a["good"] for a in v],[a["impostor_good"] for a in v]) for k,v in q.items()})
    if STAGE=="times":
        from transformers.models.whisper.generation_whisper import _dynamic_time_warping,_median_filter
        own(); m=V.m; m.set_attn_implementation("eager"); ah=m.generation_config.alignment_heads
        def starts(x,P):
            tk=[]; ow=[]
            for n,p in enumerate(P):
                for w in p.split(): t=V.tk(" "+low(w),add_special_tokens=False).input_ids; tk+=t; ow+=[n]*len(t)
            first=[ow.index(n) for n in range(len(P))]; out=[]
            for s,e,d in V.TR:
                z=np.pad(treat(tor(x),"mix",s,e,d).numpy(),6400); nf=len(z)//320; f=V.pr(z,sampling_rate=16000,return_tensors="pt").input_features.to(V.D).bfloat16()
                eo=m.model.encoder(f); o=m.model(encoder_outputs=(eo.last_hidden_state,),decoder_input_ids=torch.tensor([V.pre+tk+[V.eos]],device=V.D),output_attentions=True,use_cache=False)
                w=torch.stack([o.cross_attentions[l][0,k] for l,k in ah]).float()[:,:,:nf].cpu(); del o; w=_median_filter(w,7); w=(w-w.mean(1,keepdim=True))/(w.std(1,keepdim=True)+1e-9); w=w.mean(0)[len(V.pre)-1:-1].numpy()
                ti,fi=_dynamic_time_warping(-w.astype(np.float64)); out.append([(fi[ti==j][0]*.02-.4)*s for j in first])
            return np.median(out,0).tolist()
        for i,c in enumerate(CASES):
            if c["id"] in r: continue
            x,f,a=paced(c); r[c["id"]]=dict(true=[(s-a)/f for s in c["starts"]],clean=starts(x/np.abs(x).max()*.7,c["pieces"]),**{k:starts(bad(i,k,0),c["pieces"]) for k in "AB"}); save(r); say(c["id"],*[np.round(v,1) for v in r[c["id"]].values()])
    if STAGE=="small": small(r,say)
    if STAGE=="cremtest": cremtest(r,say)
    if STAGE=="cremwords": cremwords(r,say)
    save(r); say("done")
SMALL="a an the is as was it its in on of or at and are his this that with to for from by be but if so no not".split()
def near(a,b):
    """one letter changed, added or removed"""
    if a==b or abs(len(a)-len(b))>1: return False
    if len(a)==len(b): return sum(x!=y for x,y in zip(a,b))==1
    a,b=sorted((a,b),key=len); return any(b[:i]+b[i+1:]==a for i in range(len(b)))
def swaps(P,rng,voc):
    """every exchange tried on a text: kind, place, old, new, text"""
    w=[(x,n) for n,p in enumerate(P) for x in low(p).split()]; ws=[x for x,_ in w]; out=[]
    j=lambda i,new,cut=1: " ".join(ws[:i]+([new] if new else [])+ws[i+cut:])
    for i,x in enumerate(ws):
        if x in SMALL: out+=[("small",i,x,b,j(i,b)) for b in SMALL if near(x,b)]
        if x in("a","the"): out.append(("article",i,x,{"a":"the","the":"a"}[x],j(i,{"a":"the","the":"a"}[x]))); out.append(("article left out",i,x,"",j(i,"")))
        if x not in STOP and len(x)>=4:
            k=[(sum(p!=q for p,q in zip(x,v)),v) for v in voc if len(v)==len(x) and v!=x]; k=[(d,v) for d,v in k if d<=2]
            if k: d=min(k)[0]; b=[v for e,v in k if e==d]; b=b[rng.integers(len(b))]; out.append(("content",i,x,b,j(i,b)))
        if i and w[i][1]!=w[i-1][1] and x!="and": out.append(("and before",i,x,"and "+x,j(i,"and "+x)))
    return out
def vocab():
    from collections import Counter
    n=Counter(w for B in V.verse(W+"/verse") for l in B for w in l.lower().split()); return sorted(w for w,k in n.items() if k>=5 and w not in STOP)
def each(x,Q): return np.array([V.logp([h],Q) for h in enc(x)])
def small(r,say):
    voc=vocab()
    for i,c in enumerate(CASES):
        if c["id"] in r: continue
        S=swaps(c["pieces"],np.random.default_rng([3,i]),voc); Q=V.toks([" ".join(c["pieces"])]+[s[4] for s in S]); y={k:bad(i,k,0) for k in "AB"}; T=len(y["A"])/SR
        hv=np.mean([np.array([V.logp([h],Q) for h in C]) for C in comps(T)],0); q=[]; D={k:each(z,Q)-hv for k,z in y.items()}
        for n,s in enumerate(S,1): q.append(dict(kind=s[0],old=s[2],new=s[3],prior=float((hv[:,n]-hv[:,0]).mean()),**{k:[round(float(v),2) for v in d[:,n]-d[:,0]] for k,d in D.items()}))
        r[c["id"]]=q; save(r); say(c["id"],len(q))
def cremtest(r,say):
    vp=pool(); rng=np.random.default_rng(8)
    for n,(P,a,b) in HALF.items():
        real=" ".join(P); O=[" ".join(p) for p in itertools.permutations(P)][1:]; T=[real]+O+V.stretches(vp,len(real),1000,rng,2); Q=V.toks(T); s=V.logp(enc(crem(a,b)),Q)-np.mean([V.logp(h,Q) for h in comps(b-a)],0); r[n]=verdict(s,len(O),1000)
        top=np.argsort(-s[:1+len(O)])[:8]; per=list(itertools.permutations(range(len(P)))); r[n]["best_orders"]=[[[int(k)+1 for k in per[t]],round(float(s[t]),1)] for t in top]; say(n,r[n])
        rest=LINES[11:18]; real=" ".join(rest); T=[real]+V.wrong(rest,rng)+V.stretches(vp,len(real),1000,rng,2); Q=V.toks(T); s=V.logp(enc(crem(a,b)),Q)-np.mean([V.logp(h,Q) for h in comps(b-a)],0); r["lines 13-19 on the sound of "+n]=verdict(s,len(T)-1001,1000); say("13-19 on",n,r["lines 13-19 on the sound of "+n]); save(r)
def cremwords(r,say):
    P,a,b=HALF["lines 7-12"]; real=low(" ".join(P)); W2=[("is a message","as a message"),("clouds a storm","clouds the storm"),("a message","a passage"),("allocated such","allocated and such"),("clouds a storm","clouds storm"),("while truth is","while the truth is")]
    S=[real.replace(x,y) for x,y in W2]; assert all(real.count(x)==1 for x,_ in W2); Q=V.toks([real]+S); hv=np.mean([np.array([V.logp([h],Q) for h in C]) for C in comps(b-a)],0); br=np.array([V.logp([h],Q) for h in broad(b-a)]); p=each(crem(a,b),Q)
    for n,(x,y) in enumerate(W2,1): r[f"{x} > {y}"]=dict(prior=float((hv[:,n]-hv[:,0]).mean()),harvest=[round(float(v),2) for v in (p-hv)[:,n]-(p-hv)[:,0]],broad=[round(float(v),2) for v in (p-br)[:,n]-(p-br)[:,0]]); say(x,y,r[f"{x} > {y}"]["prior"],np.mean(r[f"{x} > {y}"]["harvest"]),np.mean(r[f"{x} > {y}"]["broad"]))
if __name__=="__main__": main()
