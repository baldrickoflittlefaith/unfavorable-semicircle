import numpy as np,sys,collections
d=np.load(sys.argv[1]);n=d["n"];img=d["img"].astype(int);bg=np.median(img,(1,2))
D=np.abs(img-bg[:,None,None]).max(3)
print("dev hist",np.histogram(D,[0,1,5,10,15,20,30,40,60,100,256])[0])
M=D>40; print("per clip",np.bincount(M.sum((1,2))),"by bg",[(b,M[bg.mean(1).round()==b].sum((1,2)).mean()) for b in np.unique(bg.mean(1).round())[:4]])
P=M.sum(0); print("position counts",P.min(),P.max(),"var/mean",P.var()/P.mean()); print("rows",P.sum(1));print("cols",P.sum(0))
print("odd/even row",P[::2].sum(),P[1::2].sum(),"col",P[:,::2].sum(),P[:,1::2].sum())
c=img[M]; print("dot colours: mean",c.mean(0),"sd",c.std(0),"distinct",len(np.unique(c,axis=0)),len(c)); print("lum hist",np.histogram(c.mean(1),16,(0,256))[0])
# local maxima only
for i in range(4):
    r=np.argwhere(M[i]); print(n[i],[(int(y),int(x),tuple(img[i,y,x].tolist())) for y,x in r])
