"E: do whole columns or rows repeat their neighbour (enlarging)? Agreement of dots, less what the smooth estimate gives."
from neigh import *
rng=np.random.default_rng(5)
for k,a in P.items():
    m=dots(a)[...,:3];s=np.clip(smooth(m,4.),0,1);print("==",k)
    for ax,n in ((1,"columns"),(0,"rows")):
        M=np.moveaxis(m,ax,0);S=np.moveaxis(s,ax,0)
        e=(M[1:]==M[:-1])-(S[1:]*S[:-1]+(1-S[1:])*(1-S[:-1]));v=(S*(1-S))[1:]>.02
        c=(e*v).sum((1,2))/np.maximum(v.sum((1,2)),1); c=np.where(v.sum((1,2))>100,c,np.nan);c=np.nan_to_num(c-np.nanmean(c)); 
        F=np.abs(np.fft.rfft(c,4096)); f=np.arange(len(F))/4096; F[f<1/70]=0
        null=[np.abs(np.fft.rfft(rng.permutation(c),4096))[f>=1/70].max() for _ in range(200)]
        t=np.argsort(-F); pk=[t[0]]
        for i in t:
            if all(abs(i-j)>20 for j in pk): pk.append(i)
            if len(pk)==4: break
        sd=1.4826*np.median(np.abs(c-np.median(c)))
        print("  ",n,"spread %.3f"%c.std(),"peaks: "+", ".join("period %.2f (%.2f x highest shuffled)"%(1/f[i],F[i]/max(null)) for i in pk),"| standing out:",[(int(i),round(float(c[i]),2)) for i in np.argsort(-c)[:8]])
