"""Lines of signs in the typefaces of this machine, shrunk to marks of 2 x 2 pixels.   PY -B analysis/bar-digits/draw.py WORK PART OF   (writes WORK/lib-PART.npz; names no path)"""
import sys,os,glob,hashlib,subprocess,string,numpy as np
from PIL import Image,ImageDraw,ImageFont
SETS={"digits":string.digits,"hex":"0123456789abcdef","lower":string.ascii_lowercase,"binary":"01","printable":"".join(map(chr,range(33,127)))}
SIZES=[3,4,5,6,7,8,9,10,11,12,64]; BOX=["line","capital to descent","capitals"]; SHRINK=["box","bilinear","bicubic","lanczos","nearest"]; COLS=24
ALL=SETS["printable"]
def fonts():
    if len(glob.glob("analysis/ramps/data/fonts/*.[to]tf"))<20: sys.exit("Font files are missing in analysis/ramps/data/fonts. To download them: python3 tools/get_fonts.py")
    a=subprocess.run(["fc-list",":","file"],capture_output=True,text=True).stdout.split("\n"); a=sorted({x.strip().rstrip(":").strip() for x in a}|set(glob.glob("analysis/ramps/data/fonts/*.[to]tf"))); a=[x for x in a if x.lower().endswith((".ttf",".otf",".ttc",".t1",".pfb"))]
    seen=set(); out=[]
    for f in sorted(a,key=os.path.basename):
        try:
            t=ImageFont.truetype(f,40,layout_engine=ImageFont.Layout.BASIC); m=[t.getmask(c).getbbox() for c in ALL]
            if any(x is None for x in m): continue
            im=[bytes(t.getmask(c)) for c in ALL]; miss=bytes(t.getmask("\uffff"))
            if len(set(im))<80 or sum(x==miss for x in im)>3: continue
            h=hashlib.md5(b"".join(im)+repr([t.getlength(c) for c in ALL]).encode()).hexdigest()
        except Exception: continue
        if h not in seen: seen.add(h); out.append(f)
    return out
def family(f):
    b=os.path.basename(f).split(".")[0].lower().replace("source-","source"); b=b.split("-")[0].split("_")[0]
    for k in ("hack","inconsolata","ligconsolata","sourcesans","dejavusansmono","dejavuserif","dejavusans","dejavumath","notosansmono","notoserif","notosans","liberationmono","liberationsans","liberationserif","droidsans","droidserif","nimbussans","adwaitasans","adwaitamono"):
        if b.startswith(k): return "inconsolata" if k=="ligconsolata" else k
    return b
def glyphs(f,em,smooth):
    "ink of every printable sign with its own advance: n x height x width (origin at column pad), advances, rows of ascent, capital top, base, descent"
    t=ImageFont.truetype(f,em,layout_engine=ImageFont.Layout.BASIC); A,D=t.getmetrics(); pad=em//2+1; adv=np.array([t.getlength(c) for c in ALL]); 
    if em==64: big=ImageFont.truetype(f,1000,layout_engine=ImageFont.Layout.BASIC); adv=np.array([big.getlength(c) for c in ALL])*.064
    W=int(np.ceil(adv.max()))+2*pad; H=A+D; G=np.zeros((len(ALL),H,W),np.float32)
    for i,c in enumerate(ALL):
        im=Image.new("L",(W,H)); d=ImageDraw.Draw(im); d.fontmode="L" if smooth else "1"; d.text((pad,0),c,255,font=t); G[i]=np.asarray(im,np.float32)/255
    hb=t.getbbox("H"); cap=min(max(int(hb[1]),0),H-1); return G,adv,pad,(0,cap,min(max(int(hb[3]),cap+1),H),H)
def kernel(k,x):
    x=np.abs(x)
    if k=="box": return (x<=.5).astype(float)
    if k=="bilinear": return np.clip(1-x,0,None)
    if k=="bicubic": a=-.5; return np.where(x<1,(a+2)*x**3-(a+3)*x**2+1,np.where(x<2,a*(x**3-5*x**2+8*x-4),0))
    return np.where(x<3,np.sinc(x)*np.sinc(x/3),0)
def weights(k,n,scale,out,edge=None):
    "out x n matrix; out pixel i covers scale*(i..i+1) of the source; edge: renormalised inside the source"
    if k=="nearest":
        M=np.zeros((out,n)); j=np.floor((np.arange(out)+.5)*scale).astype(int); g=j<n; M[np.flatnonzero(g),j[g]]=1; return M
    s=max(scale,1.); sub=8 if k=="box" else 1; c=(np.arange(out)+.5)*scale
    x=(np.arange(n*sub)+.5)/sub; M=kernel(k,(x[None]-c[:,None])/s).reshape(out,n,sub).mean(-1); full=s
    return M/np.maximum(M.sum(1,keepdims=True),1e-9) if edge else M/full
def lines(sg,n,seed): return np.random.default_rng(seed).integers(0,len(sg),(n,10))
def compose(V,adv,pad,a):
    "V signs x 2 x width, a lines x 10 -> lines x 2 x columns of source, line lengths"
    x=np.cumsum(np.c_[np.zeros(len(a)),adv[a]],1); L=x[:,-1]; W=int(np.ceil(L.max()))+2*pad+2; w=V.shape[2]; o=np.zeros((len(a),2,W+pad+w),np.float32); s=np.floor(x[:,:10]+.5).astype(int)
    for p in range(10):
        col=s[:,p,None]+np.arange(w)[None]; l=np.arange(len(a))[:,None]; o[l,:,col]+=V[a[:,p]].transpose(0,2,1)
    return o.clip(0,1)[:,:,pad:],L
def shrink(f,em,smooth,box,sh,sg,a,G=None):
    "ink 0 to 1 of the lines a, lines x 2 x COLS, and line lengths in small pixels; mean length 20"
    G=G or glyphs(f,em,smooth); I,adv,pad,(t0,cap,base,H)=G; t,b=[(t0,H),(cap,H),(cap,base)][box]; b=max(b,t+1); idx=[ALL.index(c) for c in sg]
    V=np.einsum("rh,nhw->nrw",weights(SHRINK[sh],b-t,(b-t)/2,2,True),I[idx][:,t:b],optimize=True); o,L=compose(V,adv[idx],pad,a); sc=10*adv[idx].mean()/20
    return np.einsum("cw,lrw->lrc",weights(SHRINK[sh],o.shape[2],sc,COLS),o,optimize=True),L/sc
def templates(o,L,a,n):
    "ink of each sign in its cell, its effect on the left column of the next cell, from lines 19 to 21 long"
    k=(L>18.5)&(L<21.5); o,a=o[k],a[k]
    c=np.stack([o[:,0,0:20:2],o[:,0,1:20:2],o[:,1,0:20:2],o[:,1,1:20:2]],-1); own=a[:,1:9].ravel(); x=c[:,1:9].reshape(-1,4); m=np.bincount(own,minlength=n).astype(float); T=np.stack([np.bincount(own,x[:,j],n) for j in range(4)],1)/np.maximum(m,1)[:,None]
    r=(x-T[own])[:,[0,2]].mean(1); pv=a[:,0:8].ravel(); q=np.bincount(pv,minlength=n); return T,np.bincount(pv,r,n)/np.maximum(q,1),m.min()>0
if __name__=="__main__":
    W,part,of=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); F=fonts(); out={k:[] for k in SETS}; key={k:[] for k in SETS}; tot={k:0 for k in SETS}
    if part==0: open(W+"/fonts.txt","w").write("\n".join(f"{os.path.basename(f)}\t{family(f)}" for f in F)+"\n")
    A={k:lines(SETS[k],60 if k!="printable" else 400,1) for k in SETS}
    for fi in range(part,len(F),of):
        for si,em in enumerate(SIZES):
            for sm in (1,0):
                if em==64 and not sm: continue
                try: G=glyphs(F[fi],em,sm)
                except Exception: continue
                for k in SETS:
                    ad=G[1][[ALL.index(c) for c in SETS[k]]]; tot[k]+=1
                    if ad.min()<=0 or np.std(ad)*np.sqrt(10)/ad.mean()*2>=.8 and k!="printable": continue
                    a=A[k]
                    if k=="printable":      # one-sided check: signs near the mean width only
                        pass
                    for bx in range(3):
                        for sh in range(5):
                            o,L=shrink(F[fi],em,sm,bx,sh,SETS[k],a,G) if k!="printable" else (None,None)
                            if k=="printable":
                                # each sign alone, drawn in a cell of its own advance
                                t,b=[(0,G[3][3]),(G[3][1],G[3][3]),(G[3][1],G[3][2])][bx]; b=max(b,t+1); V=np.einsum("rh,nhw->nrw",weights(SHRINK[sh],b-t,(b-t)/2,2,True),G[0][:,t:b],optimize=True); T=np.zeros((94,4),np.float32); sc=ad.mean()/2
                                for w0 in np.unique(ad):
                                    j=np.flatnonzero(ad==w0); u=V[j][:,:,G[2]:]; r=np.einsum("cw,nrw->nrc",weights(SHRINK[sh],u.shape[2],sc if abs(w0/sc-2)<.5 else w0/2,2),u); T[j]=np.stack([r[:,0,0],r[:,0,1],r[:,1,0],r[:,1,1]],-1)
                                E=np.zeros(94); ok=True; wd=ad/sc
                            else: T,E,ok=templates(o,L,a,len(SETS[k])); wd=ad/ad.mean()*2
                            if ok: out[k].append(np.c_[T,E,wd].astype(np.float32)); key[k].append((fi,em,sm,bx,sh))
        print(fi,len(F),flush=True)
    print("done",flush=True); np.savez(f"{W}/lib-{part}.npz",**{k+"_t":np.array(out[k]) for k in SETS},**{k+"_k":np.array(key[k]) for k in SETS},tot=np.array([tot[k] for k in SETS]))
