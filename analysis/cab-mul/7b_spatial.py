#!/usr/bin/env python3
"""Autocorrelation of N and CAB. python3 -I 7b_spatial.py DATA_FOLDER"""
import numpy as np,sys
S=sys.argv[1];g=np.load(S+"/mulrgb.npy").astype(int);z=np.load(S+"/meta.npz");ok=np.zeros(4096,bool);ok[z["mn"]]=1;ok=ok.reshape(64,64)
N=np.load(S+"/N.npy").astype(float); L=N.mean(2)
core=np.zeros((64,64),bool);core[23:58,28:40]=1
def ac(x,m,K):
    y=np.where(m,x-x[m].mean(),0);A=np.fft.fft2(y,(2*len(x),)*2);B=np.fft.fft2(m.astype(float),(2*len(x),)*2)
    c=np.fft.ifft2(A*A.conj()).real/np.maximum(1,np.fft.ifft2(B*B.conj()).real.round()); return c/c[0,0]
def show(x,m,K,name):
    c=ac(x,m,K);rng=np.random.default_rng(0);t=[]
    for _ in range(200):
        y=x.copy();y[m]=rng.permutation(x[m]);q=ac(y,m,K);t.append(np.abs(np.concatenate([q[0,1:K],q[1:K,:K].ravel(),q[1:K,-K:].ravel()])).max())
    print(name,"n",m.sum(),"95%% max|ac| by chance %.3f"%np.percentile(t,95))
    print("  dx",np.round(c[0,1:K],2));print("  dy",np.round(c[1:K,0],2)); print("  diag",np.round([c[i,i] for i in range(1,8)],2),"anti",np.round([c[i,-i] for i in range(1,8)],2))
    a=[(abs(c[i,j]),i,(j if j<K else j-2*len(x)),round(c[i,j],3)) for i in range(K) for j in list(range(K))+list(range(-K,0)) if (i,j)!=(0,0) and not(i==0 and j<0)]; print("  top",sorted(a,reverse=True)[:6])
show(L,ok&~core,20,"MUL N luminance outside figure"); show(L,ok,20,"MUL N all")
c=np.load(S+"/cab_bw.npy").reshape(32,32);m=c!=128;show((c>128).astype(float),m,16,"CAB")
bl=L.copy();bl[~ok]=np.nan
print(np.round(np.nanmean(bl.reshape(8,8,8,8),(1,3))).astype(int)); print("overall",np.nanmean(bl),"sd of 8x8 mean expected",np.nanstd(bl)/8)
wh=(L>245)&ok;bk=(L<8)&ok;print("white",wh.sum()/ok.sum(),"black",bk.sum()/ok.sum(),"outside figure",wh[~core].sum()/(ok&~core).sum())
