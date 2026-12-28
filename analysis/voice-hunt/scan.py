"""scan.py CODEDIR ITEMS.tsv OUTDIR [maxseconds] [minseconds]: every soundtrack x channel x speed x direction x raw/noise-reduced, 10 s windows.
Saves OUTDIR/<id>.npz: key columns K (speed, ch, rev, den, start s), V (rms, vad mean, vad max, share of frames > .5), A (AST logits for CLS), T (AST top class and its logit; -1 = not tagged)."""
import sys,os,time,subprocess; sys.path.insert(0,sys.argv[1]); from vlib import *
from concurrent.futures import ThreadPoolExecutor
SP=[1/8,1/4,1/2,1,2,4,8,16,20]; SLOW=("LOCUS","ROOT"); MIX=("MOTH 47","MOTH 55")
L=[l.rstrip("\n").split("\t") for l in open(sys.argv[2])]; O=sys.argv[3]; mx=float(sys.argv[4]) if len(sys.argv)>4 else 1e9; mn=float(sys.argv[5]) if len(sys.argv)>5 else 0
ast=AST(); vad=VAD(); lab=ast.lab
CLS=["Speech","Male speech, man speaking","Female speech, woman speaking","Child speech, kid speaking","Conversation","Narration, monologue","Babbling","Speech synthesizer","Shout","Whispering","Singing","Chant","Choir","Vocal music","Rapping","Humming","Crowd","Hubbub, speech noise, speech babble","Children shouting","Laughter","Crying, sobbing","Music","Telephone","Radio","Television","Morse code" if "Morse code" in lab else "Telephone dialing, DTMF"]
IX=torch.tensor([lab.index(c) for c in CLS],device=D); pool=ThreadPoolExecutor(1)
for id_,sr,ch,dur,n,name,path in L:
    sr,ch,dur=int(sr),int(ch),float(dur)
    if os.path.exists(f"{O}/{id_}.npz") or not mn<=dur<mx: continue
    t0=time.time(); tmp=path if path.endswith(".s16") else f"{O}/tmp_{id_}.s16"
    if tmp!=path: subprocess.run(["nice","ffmpeg","-nostdin","-v","error","-y","-threads","1","-i",path,"-map","0:a:0","-f","s16le",tmp],check=False)
    x=load(tmp,ch); dur=len(x)/sr; want=channels(x,CH) if not any(q in name for q in MIX) else ["mix"]; want=[c for c in want if c in ("mix","diff")] if dur>5*3600 else want; K=[];VV=[];AA=[];TT=[];nw=0
    for sp in SP:
        W=WIN*sp; st=np.arange(0,max(dur-.15*W,.01),W)
        if sp<1 and dur>5*3600: st=st[::16]
        elif sp<1 and dur>3000: st=st[::4]
        if any(q in name for q in SLOW) and 1<=sp<=2: st=st[::4]
        B=int(max(1,min(48,3.0e7//((WIN+2)*sp*sr)))); parts=[st[i:i+B] for i in range(0,len(st),B)]
        nxt=pool.submit(grab,x,sr,parts[0],sp)
        for i,s in enumerate(parts):
            a=nxt.result(); nxt=pool.submit(grab,x,sr,parts[i+1],sp) if i+1<len(parts) else None
            for c in want:
                y=resample(pick(a,c)); y0,r=norm(y); y1,_=norm(denoise(y)); ok=r>2e-5
                if not ok.any(): continue
                Y=torch.cat([core(y0)[ok],core(y0)[ok].flip(1),core(y1)[ok],core(y1)[ok].flip(1)]); k=int(ok.sum()); s_=np.asarray(s)[ok.cpu().numpy()]; r_=r[ok].cpu().numpy()
                v=vad(Y); vs=torch.stack([r[ok].repeat(4),v.mean(1),v.max(1).values,(v>.5).float().mean(1)],1)
                if sp>=1 or dur<1200: sel=torch.arange(len(Y),device=D)
                else: sel=torch.nonzero((v.max(1).values>.6)|(torch.rand(len(Y),device=D)<.25))[:,0]
                A=torch.full((len(Y),len(CLS)),-20.,device=D); T=torch.full((len(Y),2),-1.,device=D)
                for j in range(0,len(sel),128):
                    q=sel[j:j+128]; l=ast(Y[q]); A[q]=l[:,IX]; m=l.max(1); T[q]=torch.stack([m.indices.float(),m.values],1)
                for q in range(4): K+=[(sp,CH.index(c),q%2,q//2,z) for z in s_]
                VV.append(vs.cpu().numpy()); AA.append(A.cpu().numpy().astype(np.float16)); TT.append(T.cpu().numpy()); nw+=len(Y)
    if K: np.savez(f"{O}/{id_}.npz",K=np.array(K,np.float64),V=np.concatenate(VV),A=np.concatenate(AA),T=np.concatenate(TT),CLS=CLS)
    else: np.savez(f"{O}/{id_}.npz",K=np.zeros((0,5)),V=np.zeros((0,4)),A=np.zeros((0,len(CLS))),T=np.zeros((0,2)),CLS=CLS)
    del x; torch.cuda.empty_cache()
    if tmp!=path: os.remove(tmp)
    print(id_,name,round(dur),"s",want,nw,"windows",round(time.time()-t0),"s",flush=True)
