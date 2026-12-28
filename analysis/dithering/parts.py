"C again on the parts of the mixed panels; the two pictures of each grid against each other; flat areas of HARVEST bottom."
from methods import *
Q={"GOLDEN TR even rows":P["GOLDEN TR"][::2],"GOLDEN TR grid":P["GOLDEN TR"][1::2,1::2],"GOLDEN BR even rows":P["GOLDEN BR"][::2],"GOLDEN BR grid":P["GOLDEN BR"][1::2,1::2],"GOLDEN strip even rows":P["GOLDEN strip"][::2],"HARVEST TL grid":H7[3:320:2,1:373:2]}
def move(a,b,n=60):
    "best plain move of picture b onto a: correlation of smooth brightness"
    a=a-a.mean();b=b-b.mean();F=lambda t:np.fft.rfft2(t,(a.shape[0]*2,a.shape[1]*2)); I=lambda t:np.fft.irfft2(t,(a.shape[0]*2,a.shape[1]*2)); o=np.ones_like(a)
    c=I(np.conj(F(b))*F(a))/np.sqrt(np.maximum(I(np.conj(F(o))*F(a*a))*I(np.conj(F(b*b))*F(o)),1)); z=c[0,0]; L=[(c[y,x],y,x) for y in range(-n,n+1) for x in range(-n,n+1)]; v=max(L); return "in place %.3f, best %.3f at %d down %d across"%(z,*v)
if __name__=="__main__":
    if sys.argv[1]=="move":
        for k,a in (("GOLDEN TR",P["GOLDEN TR"][:170]),("GOLDEN BR",P["GOLDEN BR"]),("GOLDEN TL",P["GOLDEN TL"]),("HARVEST TL",H7[2:320,0:373][138:])):
            a=a.astype(np.float32).max(2);off=0;M=np.zeros(a.shape,bool);M[1::2,1::2]=1
            f=lambda w:gaussian_filter(a*w,3.)/np.maximum(gaussian_filter(w.astype(np.float32),3.),1e-6)
            print(k,"grid picture onto the other:",move(f(~M),f(M)))
        a=P["HARVEST bottom"];m=dots(a);keep=[]
        for y in range(0,a.shape[0]-23,8):
            for x in range(0,a.shape[1]-23,8):
                q=m[y:y+24,x:x+24]; t=a[y:y+24,x:x+24].max(2);r=np.percentile(t,90,axis=1)
                if all(q[i:i+12,j:j+12,3].mean()>=.8 for i in (0,12) for j in (0,12)) and r.min()>245: keep.append((y,x))
        print("HARVEST bottom: flat squares",len(keep)); S={}
        for y,x in keep:
            q=m[y:y+24,x:x+24]; 
            for n,(i,j,dy,dx) in {"next along, same colour":(0,0,0,1),"two along":(0,0,0,2),"below":(0,0,1,0),"two below":(0,0,2,0),"slant":(0,0,1,1)}.items():
                for c in range(3):
                    u=q[:24-dy,:24-dx,c];v=q[dy:,dx:,c];S.setdefault(n,[]).append(np.corrcoef(u.ravel(),v.ravel())[0,1])
            for i,j in ((0,1),(1,2),(0,2)): S.setdefault("other colour, same place",[]).append(np.corrcoef(q[...,i].ravel(),q[...,j].ravel())[0,1])
            S.setdefault("share on r g b",[]).append(q[...,:3].mean((0,1)))
        for n,v in S.items(): print("  ",n,np.round(np.nanmean(v,0),3))
        u,c=np.unique(np.concatenate([(m[y:y+24,x:x+24,:3]@np.array([4,2,1])).ravel() for y,x in keep]),return_counts=True);print("   eight colours (black blue green cyan red magenta yellow white):",dict(zip(u.astype(int).tolist(),np.round(c/c.sum(),3).tolist())))
    else:
        for k,a in Q.items(): report(k,*run(np.ascontiguousarray(a)))
