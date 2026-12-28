import sys,glob; sys.path.insert(0,sys.argv[1]); from lib import *
sr=4000; o=glob.glob(R+"/pcm/*HARVEST*")[0]; x=np.memmap(o,np.int16,"r"); T=templates(sr); N=1<<17
z=np.load(glob.glob(R+"/out/*HARVEST*")[0]); p=z["ch"]; p=p[(p[:,0]==1)&(p[:,4]>.27)&(p[:,4]-p[:,5]>.04)]; p=p[np.argsort(p[:,2])]
print([(AL[int(a[3])],round(float(a[2]),2),round(float(a[4]),2),round(float(a[5]),2)) for a in p])
for t in [1.15,416.89,738.27,2108.17,4128.66,12075.56,15605.84,22414.37,22832.21,23137.91,23584.70,23932.0,17072.6]:
    st=max(0,int((t-12)*sr)); a=x[st:st+27*sr].astype(float); r=[]
    for w in(0,1):
        C=Chunk(a,N,sr,(90,1700),w,len(a)); i0=int(t*sr)-st; r.append({c:round(float(C.ncc(np.fft.rfft(T[AL.index(c)],N),len(T[AL.index(c)]))[max(0,i0-400):i0+400].max()),2) for c in "BCEGZ3"})
    print(t,r)
m=z["mx"]; w=m[m[:,0]==1][:,3:]; print("whitened per-65s-chunk maxima, all letters: quantiles .5/.99/.999",np.quantile(w,[.5,.99,.999]).round(3)); print("other letters' top",[(AL[i],round(float(np.sort(w[:,i])[-1]),2)) for i in np.argsort(-w.max(0))[:14]])
