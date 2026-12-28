"""Letter-pair tables, limits, units and readings for read.py.  See CHECKS.txt.  Run from the project folder."""
import ctypes, glob, os, re, sys, numpy as np
C="viewer/composites/"; O=C+"one-offs/"; S=C+"series/"
# ---- characters in kinds: 26 letters, space, line end, digit, . , ' " -, other printable, unprintable, missing
cl=np.full(257,33,np.uint8)                    # 33 unprintable
for i in range(26): cl[97+i]=cl[65+i]=i
for i in range(33,127):
    if cl[i]==33: cl[i]=32
cl[[32,9]]=26; cl[[10,13]]=27; cl[48:58]=28; cl[46]=29; cl[44]=30; cl[[39,34,45]]=31; cl[256]=34
BAD,MISS,SP,NL=33,34,26,27; SIZE=np.ones(40); SIZE[28]=10; SIZE[31]=3; SIZE[32]=25; SIZE[33]=161; SIZE[27]=1
def wiki():
    "the wiki's own pages as plain text: (four fifths to learn, one fifth to set the limits)"
    A,H=[],[]
    for i,p in enumerate(sorted(glob.glob("wiki/pages/**/*.md",recursive=True))):
        t=open(p,encoding="utf-8").read(); t=re.sub(r"\A---.*?\n---\n","",t,flags=re.S); t="\n".join(l for l in t.split("\n") if not l.startswith((":::","::","|","<")))
        t=re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]",r"\1",t); t=re.sub(r"\[\[([^\]]*)\]\]",r"\1",t); t=re.sub(r"\[([^\]]*)\]\([^)]*\)",r"\1",t); t=re.sub(r"<[^>]*>|\*\*|`|^#+ |^- ","",t,flags=re.M)
        t=t.replace("’","'").replace("–","-").encode("ascii","ignore"); (H if i%5==4 else A).append(t)
    return b"\n".join(A),b"\n".join(H)
def tables():
    "T[k-1][before][this]: log2 of the chance of a character, given the one k places before it in a text"
    A,H=wiki(); a=cl[np.frombuffer(A,np.uint8)].astype(int); T=np.zeros((4,40,40),np.float32); n=np.bincount(a,minlength=40)+.5; n[33]=.002*n.sum(); U=n/n.sum()
    for k in range(1,5):
        c=np.zeros((40,40)); np.add.at(c,(a[:-k],a[k:]),1); c=c+20*U; T[k-1]=np.log2(c/c.sum(1,keepdims=True)/SIZE)      # 20 made-up pairs spread as the single letters
    return T,np.log2(U/SIZE).astype(np.float32),H
def piece(c,k,T,U):
    "E of one piece; neighbours in the row are k apart in the text"
    s=0;n=0
    for i in range(len(c)):
        p=c[i-1] if i else MISS
        if c[i]==SP and p in (SP,NL): continue
        s+=U[c[i]] if p==MISS else T[k-1,p,c[i]]; n+=1
    return s/n
def limits(T,U,H,rng):
    h=np.frombuffer(H,np.uint8); L=np.zeros((3,4),np.float32); D=L.copy(); P=L.copy(); fo=np.arange(256); fo[65:91]+=32
    for wi,W in enumerate((128,64,32)):
        for k in range(1,5):
            e=[]; u=[]; w=[]
            for _ in range(2000):
                s=rng.integers(0,len(h)-W*k); q=np.bincount(fo[h[s:s+W*k:k]],minlength=256); u.append((q>0).sum()); q[32]=0; w.append(q.max()/W); x=np.where(rng.random(W)<.05,rng.integers(0,256,W),h[s:s+W*k:k]); e.append(piece(cl[x],k,T,U))
            L[wi,k-1]=np.percentile(e,1); D[wi,k-1]=np.percentile(u,1); P[wi,k-1]=np.percentile(w,99)
    return L,D,P
class Rec(ctypes.Structure): _fields_=[(k,ctypes.c_int32) for k in "read ver stride off dir table np even odd first".split()]+[(k,ctypes.c_float) for k in ("share","margin","whole")]+[("bestpiece",ctypes.c_int32)]
def frozen(rng,f="analysis/colour-text/letters.npz"):
    "the tables and limits, made once and kept, because the wiki's pages change from hour to hour"
    if not os.path.exists(f):
        T,U,H=tables(); L=limits(T,U,H,rng); np.savez_compressed(f,T=T,U=U,L=np.array(L),H=np.frombuffer(H[:250000],np.uint8))
    z=np.load(f); return z["T"],z["U"],z["L"],z["H"].tobytes()
def engine(so,rng):
    T,U,L,H=frozen(rng); X=ctypes.CDLL(so); pf=lambda a:np.ascontiguousarray(a).ctypes.data_as(ctypes.c_void_p)
    X.setup(pf(T),pf(U),pf(L[0]),pf(L[1]),pf(L[2]),pf(cl),BAD,MISS,SP,NL); X.T,X.U=T,U; return X,L,H
# ---- readings of one unit. v: n x 3 levels (whole numbers), miss: places without a value
def ycc(a,kr,kb):
    y=kr*a[:,0]+(1-kr-kb)*a[:,1]+kb*a[:,2]; return y,(a[:,2]-y)/(2-2*kb),(a[:,0]-y)/(2-2*kr)
def rgb(y,u,v,kr,kb):
    r=y+(2-2*kr)*v; b=y+(2-2*kb)*u; return np.clip(np.stack([r,(y-kr*r-kb*b)/(1-kr-kb),b],1),0,255)
K6,K7=(.299,.114),(.2126,.0722)
def readings(v,miss):
    f=v.astype(np.float32); v=v.astype(np.int32); lum=np.rint(ycc(f,*K6)[0]).astype(np.int32); ch=dict(R=v[:,0],G=v[:,1],B=v[:,2],Y=lum); any_=miss.any()
    def out(name,b,k=1,per=None):
        "k values make one character (first at 0), or per characters come from one value"
        b=b.astype(np.uint16)
        if any_:
            if per: m=np.repeat(miss,per)[:len(b)]
            else: m=miss[:len(b)*k].reshape(-1,k).any(1) if k>1 else miss[:len(b)]
            b=np.where(m,256,b).astype(np.uint16)
        return name,b
    half=lambda x,cut: x//16 if cut else np.minimum((x+8)//16,15)
    sets=[("",v)]+[(" 709 for 601",np.rint(rgb(*ycc(f,*K7),*K6)).astype(np.int32)),(" 601 for 709",np.rint(rgb(*ycc(f,*K6),*K7)).astype(np.int32))]
    for tag,w in sets:
        for cut in (0,1):
            h=[half(w[:,i],cut) for i in range(3)]
            for a in range(3):
                for b in range(3):
                    if a!=b: yield out("N halves "+"RGB"[a]+"RGB"[b]+(" cut" if cut else "")+tag,h[a]<<4|h[b])
    for c,x in ch.items(): yield out("W "+c,x); yield out("W %s halved"%c,x//2); yield out("W %s top bit turned"%c,x^128)
    for o,w in (("RGB",v),("BGR",v[:,::-1])):
        yield out("P "+o,w.reshape(-1),per=3); yield out("P %s halved"%o,w.reshape(-1)//2,per=3); yield out("P %s 3+3+2 bits"%o,(w[:,0]>>5)<<5|(w[:,1]>>5)<<2|w[:,2]>>6)
    M=miss
    def grp(x,k,s):
        n=(len(x)-s)//k; return x[s:s+n*k].reshape(n,k)
    def outg(name,g,s,k,b):
        b=b.astype(np.uint16)
        if any_: b=np.where(grp(M,k,s).any(1),256,b).astype(np.uint16)
        return name,b
    for c,x in ch.items():
        for cut in (0,1):
            h=half(x,cut)
            for s in (0,1):
                g=grp(h,2,s)
                for lo in (0,1): yield outg("S %s start %d%s%s"%(c,s," low first" if lo else ""," cut" if cut else ""),g,s,2,g[:,1]<<4|g[:,0] if lo else g[:,0]<<4|g[:,1])
    for o,w in (("RGB",v),("BGR",v[:,::-1])):
        for cut in (0,1):
            h=half(w,cut).reshape(-1); mm=np.repeat(M,3)
            for s in (0,1):
                g=grp(h,2,s); b=(g[:,0]<<4|g[:,1]).astype(np.uint16); b=np.where(grp(mm,2,s).any(1),256,b).astype(np.uint16) if any_ else b
                yield "S %s in turn start %d%s"%(o,s," cut" if cut else ""),b
    for c,x in ch.items():
        for s in range(4):
            g=grp(x>>6,4,s); yield outg("Q %s start %d"%(c,s),g,s,4,g@[64,16,4,1]); yield outg("Q %s start %d low first"%(c,s),g,s,4,g@[1,4,16,64])
    P=np.array([128,64,32,16,8,4,2,1])
    for c,x in ch.items():
        q=(x>=128).astype(np.int32)
        for s in range(8):
            g=grp(q,8,s); a=g@P; b=g@P[::-1]
            for nm,z in (("",a),(" low first",b)): yield outg("B %s start %d%s"%(c,s,nm),g,s,8,z); yield outg("B %s start %d%s turned"%(c,s,nm),g,s,8,255-z)
        for s in range(9):
            g=grp(q,9,s)[:,1:]; a=g@P; b=g@P[::-1]
            for nm,z in (("",a),(" low first",b)): yield outg("B9 %s start %d%s"%(c,s,nm),g,s,9,z); yield outg("B9 %s start %d%s turned"%(c,s,nm),g,s,9,255-z)
    for o,w in (("RGB",v),("BGR",v[:,::-1])):
        q=(w>=128).astype(np.int32).reshape(-1); mm=np.repeat(M,3)
        for s in range(8):
            g=grp(q,8,s); a=g@P; b=g@P[::-1]; mk=grp(mm,8,s).any(1)
            for nm,z in (("",a),(" low first",b)):
                for tn,zz in (("",z),(" turned",255-z)): yield "B %s in turn start %d%s%s"%(o,s,nm,tn),np.where(mk,256,zz).astype(np.uint16)
E3=np.array([8.2,1.5,2.8,4.3,12.7,2.2,2.0,6.1,7.0,.15,.77,4.0,2.4,6.7,7.5,1.9,.1,6.0,6.3,9.1,2.8,1.0,2.4,.15,2.0,.07])
def old(b):
    "the first test's score: printable share x likeness of the letter counts (0 left out)"
    h=np.bincount(b,minlength=257)[:256].astype(float); h[0]=0; n=h.sum()
    if n<60: return 0
    ok=(h[32:127].sum()+h[10]+h[13])/n; c=h[97:123]+h[65:91]; return ok*max(0,np.corrcoef(c,E3)[0,1]) if c.sum()>40 and c.std() else 0
def score(X,v,miss=None,cap=3000):
    "read one unit in every way. returns a dict"
    n=len(v); miss=np.zeros(n,bool) if miss is None else miss; v=np.where(miss[:,None],0,v)
    R=(Rec*cap)(); nout=ctypes.c_int(0); best=Rec(); best.share=0; bm=Rec(); bm.margin=-99; ln=np.zeros(4,np.float32); names=[]; lines=[]; o=(0,""); pr=(0,"")
    lp=ln.ctypes.data_as(ctypes.c_void_p)
    for i,(nm,b) in enumerate(readings(v,miss)):
        names.append(nm); b=np.ascontiguousarray(b)
        X.row(b.ctypes.data_as(ctypes.c_void_p),ctypes.c_long(len(b)),i,R,cap,ctypes.byref(nout),ctypes.byref(best),ctypes.byref(bm),lp)
        if ln[0]>=10 and ln[2]>=.5: lines.append((nm,ln.tolist()))
        s=old(b)
        if s>o[0]: o=(s,nm)
        if ln[3]>pr[0] and len(np.unique(b[b<256]))>=20: pr=(float(ln[3]),nm)
    d=lambda r:{k:getattr(r,k) for k,_ in Rec._fields_}
    return dict(names=names,recs=[d(R[i]) for i in range(min(nout.value,cap))],nrec=nout.value,best=d(best),margin=d(bm),lines=lines,old=o,printable=pr)
def text(v,miss,rec,names):
    "the row of characters behind a record, in reading order"
    miss=np.zeros(len(v),bool) if miss is None else miss
    for i,(nm,b) in enumerate(readings(np.where(miss[:,None],0,v),miss)):
        if i==rec["read"]: break
    if rec["ver"]:
        m=np.bincount(b,minlength=257)[:256].argmax()
        if rec["ver"]==1: q=b==m; k=~q|np.r_[True,(~q[:-1])&(b[:-1]!=32)]; b=np.where(q,32,b)[k]
        else: b=b[b!=m]
    b=b[rec["off"]::rec["stride"]]; W=128 if len(b)>=256 else 64 if len(b)>=128 else 32
    return b,W
def show(b,W,p,d): 
    x=b[p*W:(p+1)*W]; x=x[::-1] if d else x; return "".join("_" if c==256 else chr(c) if 32<=c<127 else {10:"\n",13:"\r"}.get(int(c),"·") for c in x)
def marks(X,v,miss=None):
    lo=v.max(1)<55; hi=v.min(1)>200; g=np.where(lo,0,np.where(hi,1,2)).astype(np.uint8)
    if miss is not None: g=np.where(miss,3,g).astype(np.uint8)
    r=[]
    for d in (0,1):
        h=np.ascontiguousarray(g[::-1] if d else g); a=np.zeros(3*500,np.int32); k=X.marks(h.ctypes.data_as(ctypes.c_void_p),ctypes.c_long(len(h)),a.ctypes.data_as(ctypes.c_void_p),500)
        for s,l,var in a[:3*min(k,500)].reshape(-1,3):
            t=""
            for i in range(l): q=h[s+9*i+1:s+9*i+9]^(var&1); t+=chr(int("".join(map(str,q[::-1] if var&2 else q)),2))
            r.append((int(l),t,d,int(var),int(s)))
    return sorted(r,reverse=True)
def mean_E(X,b,W,k,d):
    "mean E of the pieces that are 85% printable, and its standard error"
    c=cl[b]; e=[]
    for p in range(len(c)//W):
        x=c[p*W:(p+1)*W]; m=(x==MISS).sum()
        if W-m<24 or ((x!=BAD).sum()-m)<.85*(W-m): continue
        if all(q in (SP,NL,MISS) for q in x): continue
        e.append(piece(x[::-1] if d else x,k,X.T,X.U))
    return (np.mean(e),np.std(e)/len(e)**.5,len(e)) if len(e)>1 else (-99,99,len(e))
def gain(X,v,w,miss,mw,rec,names):
    "mark 2: E of the reading above that of the shuffled copy, and in standard errors"
    b,W=text(v,miss,rec,names); c,W2=text(w,mw,rec,names); a=mean_E(X,b,W,rec["table"],rec["dir"]); z=mean_E(X,c,W2,rec["table"],rec["dir"]); g=a[0]-z[0]; return g,g/max(1e-6,(a[1]**2+z[1]**2)**.5),a[0]
