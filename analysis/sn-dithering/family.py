"""Check 2, second part: dithering/methods.py on red alone.   PY -B analysis/sn-dithering/family.py real|made [NAME ...]"""
from load import *
import importlib.util
sp=importlib.util.spec_from_file_location("dm","analysis/dithering/methods.py");dm=importlib.util.module_from_spec(sp);sp.loader.exec_module(dm)
from scipy.ndimage import gaussian_filter
OFF=dm.OFF
def sm(x,s): return gaussian_filter(x.astype(np.float32),s,mode="constant")/gaussian_filter(np.ones(x.shape,np.float32),s,mode="constant")
def main2(r):
    c=np.bincount(r.ravel(),minlength=39);o=np.argsort(-c);a=o[0];b=next(i for i in o if abs(i-a)>=5);return tuple(sorted((int(a),int(b))))
def pairs(m,s,sel):
    h,w=sel.shape;out=[]
    for dy,dx in OFF:
        y=slice(0,h-dy);y2=slice(dy,h);x=slice(max(0,-dx),w-max(0,dx));x2=slice(max(0,dx),w-max(0,-dx));q=sel[y,x]
        e=(s[y,x]*s[y2,x2])[q].sum();out.append((m[y,x]*m[y2,x2])[q].sum()/e if e>150 else np.nan)
    return np.array(out)
gap=dm.gap
def one(im,T,pal,step): return dm.nearest((im+(.5-T)*step).astype(np.float32)[...,None].repeat(3,2),pal)[...,0]
def cands(r,mid,seed=0):
    "gives name, family, setting, dots (1 = dark)"
    rng=np.random.default_rng(seed);BN=dm.bluenoise();h,w=r.shape;lo,hi=main2(r);dots=(r<=mid).astype(np.float32)
    c=np.bincount(r.ravel(),minlength=39);own=np.sort(np.argsort(-c)[:8])
    pals={"two main levels":[lo,hi],"0/38":[0,38],"0/19/38":[0,19,38],"four even":[0,12.67,25.33,38],"own 8":own}
    d=lambda x:(x<=mid*255/38).astype(np.float32)
    til=lambda T:np.tile(T,(h//len(T)+1,w//len(T)+1))[:h,:w]
    for s in (2.5,4.):
        for pn,p in pals.items():
            if pn=="0/38" and (lo,hi)==(0,38): continue
            p=np.asarray(p,np.float32); im=(hi-(hi-lo)*sm(dots,s) if pn=="two main levels" else sm(r,s)).astype(np.float32)*255/38; step=float(np.diff(p).max())*255/38
            pal=np.ascontiguousarray((p*255/38)[:,None].repeat(3,1).astype(np.float32));t=f"{s}, {pn}"
            yield "random","random",t,d(one(im,rng.random((h,w)),pal,step))
            for n in (2,4,8): yield f"Bayer {n}","ordered",t,d(one(im,til(dm.bayer(n)),pal,step))
            for n in (4,6,8): yield f"halftone {n}","ordered",t,d(one(im,til(dm.halftone(n)),pal,step))
            yield "blue-noise mask","ordered",t,d(one(im,til(BN),pal,step))
            i3=im[...,None].repeat(3,2)
            for n,(K,dv) in dm.ED.items():
                K=np.array(K,np.int64)
                for q in range(8): yield n,"error diffusion",t+f", direction {q}",d(dm.back(dm.diffuse(np.ascontiguousarray(dm.turn(i3,q)),pal,K,dv,False),q)[...,0])
            K=np.array(dm.ED["Floyd-Steinberg"][0],np.int64)
            for q in (0,2,4,6): yield "Floyd-Steinberg zigzag","error diffusion",t+f", direction {q}",d(dm.back(dm.diffuse(np.ascontiguousarray(dm.turn(i3,q)),pal,K,16,True),q)[...,0])
        for sq in (0,1):
            a=255-255*sm(dots,s)+rng.normal(0,8,(h,w))
            for n in range(1,9):
                b=np.pad(a,1,mode="edge");q=b[:-2,1:-1]+b[2:,1:-1]+b[1:-1,:-2]+b[1:-1,2:]
                if sq:q=q+b[:-2,:-2]+b[2:,2:]+b[2:,:-2]+b[:-2,2:]
                a=np.clip(a*(9 if sq else 5)-q,0,255)
                if (np.minimum(a,255-a)<=4*255/38+.1).mean()<.8: continue
                yield "sharpening","sharpening",f"{s}, {'square' if sq else 'plus'}, {n} rounds",(a<=127).astype(np.float32)
    yield "plain","plain","1.0",(sm(dots,1.)>=.5).astype(np.float32)
def run(r):
    lo,hi=main2(r);mid=(lo+hi)/2;m=(r<=mid).astype(np.float32);q=dm.squares(*m.shape,b=32 if len(m)>200 else 16);s4=sm(m,4.);F,T=pairs(m,s4,q),pairs(m,s4,~q);best={}
    for n,f,t,o in cands(r,mid):
        s=sm(o,4.);g=pairs(o,s,q);ok=np.isfinite(g)&np.isfinite(F)
        if ok.sum()<.6*np.isfinite(F).sum(): continue
        v=gap(g,F)
        if n not in best or v<best[n][0]: best[n]=(v,gap(pairs(o,s,~q),T),f,t)
    return gap(F,T),sorted((b[1],n,b[2],b[3],b[0]) for n,b in best.items())
if __name__=="__main__":
    np.set_printoptions(precision=2,suppress=True,linewidth=200)
    if sys.argv[1]=="real":
        for n,d in S.items():
            r=d["red"];lo,hi=main2(r);m=(r<=(lo+hi)/2).astype(np.float32);print(f"{n}: main levels {lo}, {hi}; dark dots {m.mean():.3f}")
            v=dict(zip(OFF,pairs(m,sm(m,4.),np.ones(m.shape,bool))))
            for dy in range(4): print("   ",dy,"down:"," ".join("  -- " if (dy,dx) not in v else "%5.2f"%v[(dy,dx)] for dx in range(-6,7)))
            dm.report(n,*run(r))
    else:
        tot={}
        for n,d in S.items():
            if sys.argv[2:] and n not in sys.argv[2:]: continue
            r=d["red"];lo,hi=main2(r);seen=set()
            for name,f,t,o in cands(r,(lo+hi)/2,seed=77):
                if not (t.startswith("2.5, two main") or f in("sharpening","plain")) or f=="sharpening" and (not t.startswith("2.5") or not t.endswith("4 rounds")) or "direction" in t and not t.endswith(("0","5")) and "zigzag" not in name or "zigzag" in name and not t.endswith(("0","6")): continue
                if (name,t) in seen: continue
                seen.add((name,t));top=dm.report(f"made from {n} with {name} ({t})",*run(np.where(o>0,lo,hi)));k=tot.setdefault(n,[0,0]);k[1]+=1;k[0]+=top==f
        print("right family:",tot)
