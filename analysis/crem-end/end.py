"""end.py WORKDIR OUTDIR STAGE : the measurements of CHECKS.txt with the program for speech, from the project folder. WORKDIR = the one of ../crem-control/run.sh (recordings, verse, r/strength.json), only read.
Stages: crem, times, control, tail, letters. Results: OUTDIR/STAGE.json. 'letters' needs no graphics card, the others about 5 GB of one"""
import sys,os,json,time,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); W,O,ST=sys.argv[1:4]; os.makedirs(O,exist_ok=True)
sys.path[:0]=[H+"/../crem-control",H+"/../poem/voices",H+"/../poem/crem"]
E0,A0=40.95,19.5; t0=time.time(); say=lambda *a:print(f"{time.time()-t0:6.0f}",*a,flush=True)
def cuts(t): w=t.split(); return [" ".join(w[:k]) for k in range(1,len(w)+1)]
if ST=="letters":
    from score import L,verse,stretches,ids,vit,path
    import score as Z
    N=np.load(H+"/../poem/crem/letters-heard-crem.npz"); V=verse(W+"/verse"); rng=np.random.default_rng(3); Vs=stretches(V,len(L[11]),200,rng,2); base=" ".join(L[:11]); out={}
    M={k:np.log(N[k][int(1.2/.02):int(E0/.02)]+1e-5) for k in "AB"}
    f=lambda s:np.mean([vit(E.astype(float),ids(s)) for E in M.values()]); b=f(base); tr=[f(base+" "+c)-b for c in cuts(L[11])]; rv=[max(f(base+" "+c)-b for c in cuts(v)) for v in Vs]
    print(f"lines 1 to 12 over the whole sound: {b:.1f}. Gain with line 13 cut after 1 to 9 words:",np.round(tr,1),f"\nbest gain of 200 other verses: middle {np.median(rv):.1f}, best {max(rv):.1f}, as good as line 13's best: {sum(r>=max(tr) for r in rv)}")
    for k,E in M.items():
        for lab,s in (("lines 1 to 12",base),("and line 13 to its best cut",base+" "+cuts(L[11])[int(np.argmax(tr))])):
            a,z=path(E.astype(float),ids(s)); i=s.index(L[10]); print(f"program {k}, {lab}: line 12 from {1.2+a[i]*.02:.2f} to {1.2+z[i+len(L[10])-1]*.02:.2f} s")
    sys.exit()
sys.argv=["control.py",W,"none"]
import torch
if os.environ.get("CPU"):      # the same program on one processor core: ../poem/voices/voices.py with its two lines for the graphics card changed
    import types; m=types.ModuleType("voices"); m.__file__=H+"/../poem/voices/voices.py"; sys.modules["voices"]=m; src=open(m.__file__).read()
    for a,b in(('D="cuda"; torch.cuda.set_per_process_memory_fraction(.6)','D="cpu"'),("set_num_threads(2)","set_num_threads(1)")): assert a in src; src=src.replace(a,b)
    torch.cuda.set_per_process_memory_fraction=lambda *a:None; exec(compile(src,m.__file__,"exec"),m.__dict__)
import control as C
from transformers import DynamicCache,EncoderDecoderCache
import threading,gc
V=C.V; torch.set_grad_enabled(False)
if V.D=="cuda": torch.cuda.set_per_process_memory_fraction(.29)      # 4.7 GB, and about 0.5 GB that the driver takes
def watch():
    """stops this program if it holds more than 5.5 GB of memory"""
    while True:
        k=int(next(l for l in open("/proc/self/status") if l.startswith("VmRSS")).split()[1])/1048576
        if k>5.8: print(f"stopped by itself: {k:.1f} GB of memory",flush=True); os._exit(3)
        time.sleep(.2)
threading.Thread(target=watch,daemon=True).start()
def encode(x,ch,rate):
    """as in ../poem/voices/voices.py, but one treatment at a time, which needs an eighth of the memory"""
    out=[]
    for s,e,d in V.TR:
        z=np.pad(C.treat(x,ch,s,e,d,rate).numpy(),6400); assert len(z)<=480000
        with torch.inference_mode(): out.append(V.m.model.encoder(V.pr(z,sampling_rate=16000,return_tensors="pt").input_features.to(V.D).bfloat16()).last_hidden_state.clone())
        gc.collect()
    return out
V.encode=encode
V=C.V; tk=V.tk; SR=C.SR; LN=[l.lower() for l in V.L]; words=lambda t:[tk(" "+w,add_special_tokens=False).input_ids for w in t.lower().split()]
@torch.inference_mode()
def gains(X,base,conts):
    """log p of the words of each continuation after base, summed up to each word's end: list over texts of arrays [treatments, cuts]"""
    bt=V.toks([base])[0][len(V.pre):-1]; q=[]; ends=[]
    for c in conts: w=words(c); q.append(V.pre+bt+sum(w,[])); ends.append(np.cumsum([len(x) for x in w])-1)
    assert q[0]==V.toks([base+" "+conts[0]])[0][:-1]; n0=len(V.pre)+len(bt); o=sorted(range(len(q)),key=lambda i:len(q[i])); R=[[None]*len(X) for _ in q]; B=16 if V.D=="cpu" else 64
    for k,h in enumerate(X):
        for l,f in zip(V.m.model.decoder.layers,V.OWN): l.encoder_attn.forward=f
        V.KV[0]=V.cross(h)
        for li,l in enumerate(V.m.model.decoder.layers): l.encoder_attn.forward=V.shared(l.encoder_attn,li)
        c0=EncoderDecoderCache(DynamicCache(),DynamicCache()); y0=V.m.model.decoder(input_ids=torch.tensor([q[0][:n0-1]],device=V.D),encoder_hidden_states=h,past_key_values=c0,use_cache=True); kv=[(l.keys,l.values) for l in c0.self_attention_cache.layers]      # the lines before are read once
        for i in range(0,len(o),B):
            j=o[i:i+B]; n=len(j); w=max(len(q[a]) for a in j); I=torch.tensor([q[a]+[V.eos]*(w-len(q[a])) for a in j],device=V.D); cc=DynamicCache()
            for li,(u,v) in enumerate(kv): cc.update(u.expand(n,-1,-1,-1),v.expand(n,-1,-1,-1),li)
            z=V.m.model.decoder(input_ids=I[:,n0-1:-1],encoder_hidden_states=h.expand(n,-1,-1),past_key_values=EncoderDecoderCache(cc,DynamicCache()),use_cache=True).last_hidden_state
            lp=V.m.proj_out(z).float().log_softmax(-1).gather(2,I[:,n0:,None])[...,0].cumsum(1).cpu().numpy()
            for a,r in zip(j,lp): R[a][k]=r[ends[a]]
    return [np.array(r) for r in R]
def diff(P,Cs): return [p.mean(0)-np.mean([c[i].mean(0) for c in Cs],0) for i,p in enumerate(P)]
def verdict(D,nn,nv):
    """D: gains per cut; first the text itself, then nn named rivals, then nv verses, then wrong orders"""
    s=np.array([d.max() for d in D]); n,v,w=s[1:1+nn],s[1+nn:1+nn+nv],s[1+nn+nv:]; lim=nv//100
    return dict(S=float(s[0]),cut=int(D[0].argmax())+1,per_cut=[round(float(x),2) for x in D[0]],named_best=float(n.max()),named_good=int((n>=s[0]).sum()),verse_good=int((v>=s[0]).sum()),verse_mid=float(np.median(v)),verse_best=float(v.max()),verse_p99=float(np.sort(v)[-lim-1]),n_verse=nv,order_good=int((w>=s[0]).sum()),n_order=len(w),
        ok=bool(s[0]>=3 and (v>=s[0]).sum()<=lim and (n>=s[0]).sum()==0))
ENC={}
def starts(x,pieces):
    """start of every word, median of the 8 treatments, seconds from the start of x (as 'times' of control.py)"""
    from transformers.models.whisper.generation_whisper import _dynamic_time_warping,_median_filter
    C.own(); m=V.m; m.set_attn_implementation("eager"); ah=m.generation_config.alignment_heads; w=[t for p in pieces for t in words(p)]; T=sum(w,[]); f0=np.cumsum([0]+[len(t) for t in w])[:-1]; out=[]
    key=hash(x.tobytes())
    if key not in ENC:
        ENC.clear(); ENC[key]=[]
        for s,e,d in V.TR:
            z=np.pad(C.treat(C.tor(x),"mix",s,e,d).numpy(),6400); f=V.pr(z,sampling_rate=16000,return_tensors="pt").input_features.to(V.D).bfloat16()
            with torch.inference_mode(): ENC[key].append((len(z)//320,m.model.encoder(f).last_hidden_state))
    for (s,_,_),(nf,eo) in zip(V.TR,ENC[key]):
        with torch.inference_mode(): o=m.model(encoder_outputs=(eo,),decoder_input_ids=torch.tensor([V.pre+T+[V.eos]],device=V.D),output_attentions=True,use_cache=False)
        a=torch.stack([o.cross_attentions[l][0,k] for l,k in ah]).float()[:,:,:nf].cpu(); del o; a=_median_filter(a,7); a=(a-a.mean(1,keepdim=True))/(a.std(1,keepdim=True)+1e-9); a=a.mean(0)[len(V.pre)-1:-1].numpy()
        ti,fi=_dynamic_time_warping(-a.astype(np.float64)); out.append([(fi[ti==j][0]*.02-.4)*s for j in f0])
    return np.median(out,0)
def follow(x,pieces,vs):
    """start of the first word after pieces, middle value over other verses cut after five words"""
    n=sum(len(p.split()) for p in pieces); return [float(starts(x,pieces+[" ".join(v.split()[:5])])[n]) for v in vs]
r=json.load(open(f"{O}/{ST}.json")) if ST=="control" and os.path.exists(f"{O}/{ST}.json") else {}
save=lambda:json.dump(r,open(f"{O}/{ST}.json","w"),indent=1)
if ST=="times":
    x=C.crem(A0,E0); P=LN[5:11]; vs=V.stretches(C.pool(),len(LN[11]),40,np.random.default_rng(5),2); n=sum(len(p.split()) for p in P)
    s=starts(x,P)+A0; r["nothing follows"]=dict(line12=s[-6:].tolist()); say("nothing follows: the words of line 12 begin at",np.round(s[-6:],2))
    f=[a+A0 for a in follow(x,P,vs)]; r["other verse follows"]=f; say(f"40 other verses follow: line 12 ends at {np.median(f):.2f} (5 to 95%: {np.percentile(f,5):.2f} to {np.percentile(f,95):.2f})"); r["line 13 follows"]={}
    for k,c in enumerate(cuts(LN[11]),1): s=starts(x,P+[c])+A0; r["line 13 follows"][k]=s[-k-6:].tolist(); say(f"line 13 cut after {k}: line 12 begins {s[-k-6]:.2f}, 'wishes' {s[-k-1]:.2f}; then",*[f"{w}@{t:.2f}" for w,t in zip(c.split(),s[-k:])])
if ST in("crem","tail"):
    a=A0 if ST=="crem" else 34.6; base=" ".join(LN[5:11] if ST=="crem" else LN[10:11]); rng=np.random.default_rng(1); named=[l for i,l in enumerate(LN) if i!=11]; vs=V.stretches(C.pool(),len(LN[11]),1000,rng,2); T=[LN[11]]+named+vs+[t.lower() for t in V.wrong([LN[11]],rng)]
    p=gains(C.enc(C.crem(a,E0)),base,T)
    for lab,c in (("harvest",C.comps(E0-a)),("broad",[C.broad(E0-a)])):
        D=diff(p,[gains(h,base,T) for h in c]); r[lab]=verdict(D,len(named),1000); r[lab]["named"]={n:round(float(d.max()),2) for n,d in zip(named,D[1:])}; r[lab]["best_verses"]=[[T[i],round(float(D[i].max()),2)] for i in sorted(range(18,1018),key=lambda i:-D[i].max())[:12]]; say(lab,r[lab])
    r["each treatment"]=p[0].round(2).tolist()
if ST=="control":
    D0=float(json.load(open(O+"/times.json"))["D"]) if "D" in json.load(open(O+"/times.json")) else 40.9-float(np.median(json.load(open(O+"/times.json"))["other verse follows"])); say(f"D = {D0:.2f} s"); CP=C.cremprofile()
    for i,c in enumerate(C.CASES):
        if c["id"] in r: continue
        x,f,a=C.paced(c); s6=(c["starts"][5]-a)/f; e6=(c["b"]-a)/f; d=min(D0,.75*(e6-s6)); P=[p.lower() for p in c["pieces"]]; base=" ".join(P[:5]); rng=np.random.default_rng([4,i]); pool=C.pool(c); oth=[o.lower() for o in c["other"]]; q=dict(tail=d,start6=s6)
        cl=starts(x/np.abs(x).max()*.7,P)[-len(P[5].split()):]; q["words_begun"]=int((cl<s6+d).sum()); vs=V.stretches(pool,len(P[5]),300,rng,2); vo=V.stretches(pool,len(oth[0]),300,rng,2); al=[v for v in vs[:10]]
        n1=P[:5]+oth; T1=[P[5]]+n1+vs; n3=P[:5]+oth[1:]; T3=[oth[0]]+n3+vo; T=T1+T3; k1=len(T1); cut=int(s6*SR)
        cH=[gains(h,base,T) for h in C.comps(s6+d)]; cF=[gains(h,base,T1) for h in C.comps(s6)]
        for K in "AB":
            step=C.level(i,K,0); y=C.distort(x,K,step,CP,i); full=y[:int((s6+d)*SR)]; D=diff(gains(C.enc(full),base,T),cH); q["hit "+K]=verdict(D[:k1],len(n1),300); q["other line "+K]=verdict(D[k1:],len(n3),300)
            q["nothing after "+K]=verdict(diff(gains(C.enc(y[:cut]),base,T1),cF),len(n1),300)
            z=C.distort(np.r_[x[:cut],np.zeros(int(d*SR))],K,step,CP,i); q["no voice after "+K]=verdict(diff(gains(C.enc(z),base,T1),[g[:k1] for g in cH]),len(n1),300)
            q["end5 "+K]=[t-s6 for t in follow(full,P[:5],al)]
            V.m.set_attn_implementation("sdpa")
        r[c["id"]]=q; save(); say(c["id"],f"tail {d:.1f} s, words begun {q['words_begun']}",*[f"{n}: S {v['S']:.1f} cut {v['cut']} verse {v['verse_good']} named {v['named_good']} {'PASS' if v['ok'] else 'no'} |" for n,v in q.items() if isinstance(v,dict)])
if ST=="check":      # the shortcut in gains() against the plain sum of ../poem/voices/voices.py
    X=C.enc(C.crem(A0,E0))[:2]; b=" ".join(LN[5:11]); c=[LN[11],LN[0],LN[3]]; g=gains(X,b,c); z=V.logp(X,V.toks([b]))[0]; r=[[float(a[:,-1].mean()),float(v-z)] for a,v in zip(g,V.logp(X,V.toks([b+" "+t for t in c])))]; say("this script, voices.py:",r)
save(); say("done")
