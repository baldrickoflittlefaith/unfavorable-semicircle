import numpy as np
S=__import__("os").environ["B49999"]+"/"; x=np.load(S+"src.npy").astype(float); sr=44100; R=2400.
K=np.arange(-24,25); UP=4   # taps at 9,600 a second, +-2.5 ms
def taps(n):  # features for values number n (time n/R)
    q=((n[:,None]/R)+K[None]/(R*UP))*sr; i=np.floor(q).astype(int); fr=q-i; k=np.arange(-6,8); o=np.zeros(q.shape)
    for j in k: o+=x[np.clip(i+j,0,len(x)-1)]*np.sinc(fr-j)*np.cos(np.pi*(fr-j)/16)**2
    return o
def table(first,rows): return first+np.arange(rows*68).reshape(rows,68)
# export row: class 0-3 (bytes 1-3 = 255), super 4-7 = 0, outer bytes 10,11 = 0, name bytes 14,15 = 0, number 18,19 = 0, flags 20-23 free, size byte 27 = 0, offset byte 31 = 0, 32-59 = 0 (three switches, serial number of 16 bytes), 60-67 free
KN={**{c:255. for c in (1,2,3)},**{c:0. for c in (4,5,6,7,10,11,14,15,18,19,27,31)},**{c:0. for c in range(32,60)}}
def fit(first,rows,lam=3.):
    T=table(first,rows); c=np.array(list(KN)); X=taps(T[:,c].ravel()); y=np.tile(np.array([KN[i] for i in c]),rows)
    X1=np.c_[X,np.ones(len(X))]; sc=X.std(); A=X1.T@X1; A[:-1,:-1]+=np.eye(len(K))*len(X)*(lam*.01)**2; w=np.linalg.solve(A,X1.T@y); r=X1@w-y
    return w,r.std(),X1@w,y
def read(w,n): return np.c_[taps(n),np.ones(len(n))]@w
if __name__=="__main__":
    t=109+107*68/2400; g=int(round(t*2400)); res=[]
    for off in range(-40,41):
        w,s,_,_=fit(g+off,500); res.append((s,off))
    res.sort(); print("start guess",g,"best offsets",res[:6]); f=g+res[0][1]
    for ph in range(-3,4):
        pass
    w,s,p,y=fit(f,500); print("rms error on the known bytes",s,"255s:",p[y>0].mean(),p[y>0].std(),"zeros",p[y==0].mean(),p[y==0].std()); np.save(S+"w.npy",w); np.save(S+"first.npy",f)
    v=read(w,table(f-68*4,640).ravel()).reshape(-1,68)
    np.set_printoptions(linewidth=260); print(np.round(v[:14,:36]).astype(int)); print(np.round(v[300:312,:36]).astype(int)); print("column means",np.round(v[4:500].mean(0)).astype(int))
