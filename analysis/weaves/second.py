"E. Pull the second pictures out, save them, and compare each with every other picture.   python -B analysis/weaves/second.py PICS.npz save|place|move [part of 2]"
import numpy as np, sys, os
from PIL import Image
from scipy.ndimage import gaussian_filter as g
from scipy.fft import rfft2, irfft2, next_fast_len as L
Z=np.load(sys.argv[1]); W="analysis/weaves/"; D="sources/community-wiki/docs/"; rng=np.random.default_rng(5)
pic=lambda k:Z[k].astype(np.float32); G=pic("GOLDEN-2022"); H=pic("HARVEST")[:,np.arange(750)%15!=8]; J=pic("JALVINSACH"); F=pic("FOND")
def oo(a,y0,x0): y,x=np.mgrid[:a.shape[0],:a.shape[1]]; return ((y+y0)%2==1)&((x+x0)%2==1)
BOX={"GOLDEN TL":(G,0,376,0,384),"GOLDEN TR":(G,0,376,386,769),"GOLDEN BL":(G,386,674,0,384),"GOLDEN BR":(G,386,674,386,769),"GOLDEN strip":(G,676,769,0,769),"HARVEST top left":(H,138,320,0,372),"HARVEST flag":(H,2,138,0,372)}
T={}   # name: colours at full size, which places belong, size step to close up, where from
for k,(a,y0,y1,x0,x1) in BOX.items(): b=a[y0:y1,x0:x1]; T[k+" grid"]=(b,oo(b,y0,x0),(2,2),(y0,x0),k)
r=F[30:220]-F[30:220].mean(0); band=np.median(r,1); s=np.array([np.corrcoef(r[:,x].ravel(),band.ravel())[0,1] for x in range(200)]); cA=np.broadcast_to(s>.5,F.shape[:2])
T["FOND bands"]=(F,cA,(1,2),(0,0),"FOND"); T["FOND lines"]=(F,~cA,(1,2),(0,0),"FOND")
y=np.broadcast_to(np.arange(500)[:,None],(500,500)); T["JALVINSACH even rows"]=(J,(y%2==0)&(y>=4),(2,1),(0,0),"JALVINSACH"); T["JALVINSACH odd rows"]=(J,(y%2==1)&(y>=4),(2,1),(0,0),"JALVINSACH")
def closed(n):
    a,m,_,_,_=T[n]; ys=np.flatnonzero(m.any(1)); xs=np.flatnonzero(m.any(0)); return np.clip(a[np.ix_(ys,xs)],0,255).astype(np.uint8)
if sys.argv[2]=="save":
    for n in T:
        c=closed(n); Image.fromarray(c).save(W+"second-"+n.lower().replace(" ","-")+".png"); print(n,c.shape[1],"x",c.shape[0])
    sys.exit()
# the other pictures
P={}
for k in Z:
    if Z[k].shape[1]<5000 and k not in ("GOLDEN","GOLDEN-2022","HARVEST","DEPTH","FOND","JALVINSACH","LOCK-video"): P[k]=pic(k)
t=np.asarray(Image.open("sources/web-finds/tomasf.se/20180926145529_DEPTH_composite.png").convert("RGBA")).astype(np.float32); P["DEPTH"]=np.where(t[...,3:]>0,t[...,:3],-999)
for k,(a,y0,y1,x0,x1) in list(BOX.items())+[("HARVEST top right",(H,2,288,376,700)),("HARVEST bottom",(H,330,700,0,700))]: P[k]=a[y0:y1,x0:x1]
P["FOND"],P["JALVINSACH"]=F,J
rr=np.fromfile("viewer/composites/one-offs/redloc.rgb",np.uint8); P["REDLOC"]=rr[:90*90*3].reshape(90,90,3).astype(np.float32)
if sys.argv[2]=="place":
    # E1. whole pictures at their own numbering
    full={k:v for k,v in P.items() if k.split()[0] not in ("GOLDEN","HARVEST")}; full["HARVEST"]=pic("HARVEST"); full["HARVEST 700"]=H; full["GOLDEN"]=G; full["DUAL"]=pic("DUAL")
    print("second picture | other picture | how | places both lit | within 6 levels | slid 200 times: mean, most   (only lines above all 200 slides and 20 over the mean; tried counts them all)"); tried=0
    for n,(a,m,st,(y0,x0),src) in T.items():
        w0={"GOLDEN":769,"HARVEST":700,"FOND":200,"JALVINSACH":500}[src.split()[0]]; ys,xs=np.where(m&(a.max(2)>24)); v=a[ys,xs]; Y,X=ys+y0,xs+x0; pure=(np.minimum(v,255-v).max(1)<=12)
        for k,q in full.items():
            if k.split()[0]==src.split()[0]: continue
            h,w=q.shape[:2]; fl=q.reshape(-1,3)
            for how,i,ok in (("same row and column",Y*w+X,(Y<h)&(X<w)),("same number",Y*w0+X,Y*w0+X<h*w),("closed up",(Y//st[0])*w+X//st[1],(Y//st[0]<h)&(X//st[1]<w)),("closed up, from the panel's corner",(ys//st[0])*w+xs//st[1],(ys//st[0]<h)&(xs//st[1]<w))):
                ok=ok&~pure
                if ok.sum()<200: continue
                tried+=1; i,vv=i[ok],v[ok]; f=lambda s:int((np.abs(fl[(i+s)%(h*w)]-vv).max(1)<=6).sum()); c=f(0); z=[f(s) for s in rng.integers(1000,max(1001,h*w-1000),200)] if h*w>3000 else [0]
                if c>max(z) and c>np.mean(z)+20: print(n,"|",k,"|",how,"|",len(i),"|",c,"| %.1f, %d"%(np.mean(z),max(z)),flush=True)
    print("comparisons tried",tried); sys.exit()
# E2. moved, resized, turned
for k,n in dict(BRILL16="BRILL_composite.full.png",NIL="NIL_composite_combined.png",NUMBERED2="Numbered_2016-07-12_composite.full.png",UNNAMED="og_series_100.full.png",NEO="Neosquare.full.png",AZO="AZO_0_composite_RGB_600x327_1x1.full.png",ROOT="ROOT-alpha.full.png",STRAND="Strand_599.full.png",SECOND="SECOND.composite.reduced.jpg",
    FMI="FMI_93s.full.png",REVI="REVI.full.png",DDRDONE="Ddr_done.full.png",LEE="Lee_combined.png",EL="El_partial_composite.png",MUL="MUL_composite.png",COEF="COEF_unadjusted_composite.full.png",DIFF="DIFF_36.full.png",LOYAL="Loyal_composite.full.png",BERING="Bering_original_picture.png",CAB="cab.n25.full.png").items():
    if os.path.exists(D+n):
        i=Image.open(D+n).convert("RGB"); f=min(1,1000/max(i.size)); i=i.resize((max(8,int(i.width*f)),max(8,int(i.height*f))),Image.BOX) if f<1 else i; P["(community) "+k]=np.asarray(i).astype(np.float32)
    else: print("not found",n)
def norm(a,m,sc):
    "brightness, smoothed 2 pixels at the size it is compared at, broad light (12) off, resized"
    b=np.where(m,a.max(2),0).astype(np.float32); o=m.astype(np.float32); h,w=b.shape; sy,sx=sc; k=(max(.5,2/sy),max(.5,2/sx)); b,o=g(b,k),g(o,k); b=b/np.maximum(o,1e-3); o=o>.05
    ny,nx=max(8,round(h*sy)),max(8,round(w*sx)); iy=np.minimum(((np.arange(ny)+.5)/sy).astype(int),h-1); ix=np.minimum(((np.arange(nx)+.5)/sx).astype(int),w-1); b,o=b[np.ix_(iy,ix)],o[np.ix_(iy,ix)].astype(np.float32)
    l=g(b*o,12)/np.maximum(g(o,12),1e-3); return (b-l)*o,o
def best(t,tm,p,pm):
    t,tm,p,pm=[q.astype(np.float64) for q in (t,tm,p,pm)]
    n=[L(t.shape[i]+p.shape[i]) for i in (0,1)]; f=lambda a:rfft2(a,n); I=lambda a:irfft2(a,n); c=lambda x,y:I(np.conj(x)*y)
    ft,fm,ft2,fp,fq,fp2=f(t),f(tm),f(t*t),f(p),f(pm),f(p*p); N=np.maximum(c(fm,fq),1); st,sp=c(ft,fq),c(fm,fp); a,b=(c(ft2,fq)-st**2/N)/N,(c(fm,fp2)-sp**2/N)/N; a0,b0=(t*t).sum()/tm.sum(),(p*p).sum()/pm.sum(); ok=(N>=tm.sum()/3)&(a>.2*a0)&(b>.2*b0)   # not over empty parts
    r=np.where(ok,(c(ft,fp)-st*sp/N)/N/np.sqrt(np.maximum(a*b,1e-6)),-1)
    y,x=np.unravel_index(r.argmax(),r.shape); return float(r[y,x]),int(y-n[0]*(y>=p.shape[0])),int(x-n[1]*(x>=p.shape[1])),float(N[y,x]/tm.sum())
C={"known: RELOCK":(P["RELOCK"],P["RELOCK"][...,0]>=0,(1,1),0,"RELOCK"),"known: BRINE":(P["BRINE"],P["BRINE"][...,0]>=0,(1,1),0,"BRINE"),"known: DEPTH":(P["DEPTH"],P["DEPTH"][...,0]>=0,(1,1),0,"DEPTH")}
names=list(T)+list(C); part=int(sys.argv[3]); names=names[part::2]
for n in names:
    a,m,st,_,src=(T|C)[n]; m=m&(a[...,0]>=0); R=[]; full=[("",norm(a,m,(1/st[0],1/st[1])))]
    if st!=(1,1) and st!=(2,2): full=[("closed ",norm(a,m,(1/st[0],1/st[1]))),("square ",norm(a,m,(.5,.5)))]
    for k,q in P.items():
        if k==src or (src.startswith("GOLDEN") and k==src): continue
        o=None
        for s in (.25,.5,1,2):
            if max(q.shape[:2])*s>1300 or min(q.shape[:2])*s<16: continue
            p,pm=norm(q,q[...,0]>=0,(s,s))
            for u in range(8):
                p1,m1=[np.rot90(v[:,::-1] if u>3 else v,u%4) for v in (p,pm)]
                for f,(t,tm) in full:
                    if p1.size<t.size/3: continue
                    z=best(t,tm,np.ascontiguousarray(p1),np.ascontiguousarray(m1)); 
                    if o is None or z[0]>o[0]: o=z+(s,u,f)
        if o: R.append((o,k))
    R.sort(key=lambda r:-r[0][0]); print(n+": "+"; ".join("%s %.3f (size %s, turn %d%s, %sshift %d %d, overlap %.2f)"%(k,o[0],o[4],o[5]%4*90," mirrored" if o[5]>3 else "",o[6],o[1],o[2],o[3]) for o,k in R[:4])+" | middle %.3f of %d"%(np.median([o[0] for o,_ in R]),len(R)),flush=True)
