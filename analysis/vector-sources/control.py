"""Imitations. extrude(): a drawing given thickness, rebuilt on a grid of 1 level, with errors like a video's. chart(): a drawing as FEND's third chart shows it."""
import os, sys, json, subprocess, numpy as np; from scipy import ndimage as nd
import svg
def pick(W,n,seed,least=6,before="2017-03",sets=("ocal14","ocal06","ocal12","ocal17","ocal02")):
    """n drawings at random with at least LEAST filled paths: (name, filled paths)"""
    rows=[l.rstrip("\n").split("\t") for s in sets for l in open(f"{W}/lib/{s}.tsv")]; c={}
    for r in rows: c.setdefault((r[0],r[1],r[2]),set()).add(r[4]) if r[3]=="path" or least<2 else None
    k=sorted(a for a,b in c.items() if len(b)>=least and a[2]<before); r=np.random.default_rng(seed); k=[k[i] for i in r.choice(len(k),n,replace=False)]; return [(a,filled(b)) for a,b in read(W,k)]
def read(W,keys):
    """the drawings themselves, read again from the archives, in the order asked for"""
    d={}
    for s in sorted({k[0] for k in keys}):
        want={k[1]:k for k in keys if k[0]==s}
        from library import drawings
        for name,date,b in drawings(s):
            if name in want and want[name] not in d: d[want[name]]=svg.paths(b)
            if all(v in d for v in want.values()): break
    return [(k,d[k]) for k in keys if k in d]
def filled(ps):
    f=[p for p in ps if p[3]] or ps; N=128; b=svg.bbox(f); A=np.array([int(g.sum()) for g in svg.mask(f,N,b)]); page=(b[2]-b[0])*(b[3]-b[1])*svg.frame(b,N)[0]**2; keep=A<.93*page; return [p for p,k in zip(f,keep) if k] if keep.any() else f
FR=np.array([81,55,34,10])
def extrude(ps,seed,turn=None,smooth=1.,noise=1.):
    """points (whole levels) on the surface of the drawing pushed out; every path of 8 pixels or more, later ones nearer. The drawing is turned by a random angle and has DUAL's size"""
    r=np.random.default_rng(seed); t=r.uniform(0,2*np.pi) if turn is None else turn; R=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]]); q=[(p[0]@R.T,*p[1:]) for p in ps]; N=256; b=svg.bbox(q); m=svg.mask(q,N,b,pad=16); A=np.array([int(g.sum()) for g in m]); use=[i for i in range(len(m)) if A[i]>=8]; S=np.zeros((N,N,128),bool); ms=[]
    for j,i in enumerate(use): f=int(FR[min(3,4*j//max(len(use),1))]); k=int(min(120,f+r.integers(6,80))); S[...,f:k+1]|=m[i][...,None].astype(bool); ms.append((m[i],f,k))
    X=nd.gaussian_filter(np.pad(S.astype(np.float32),((0,0),(0,0),(4,4))),smooth)>.5; e=X&~nd.binary_erosion(X); y,x,z=np.nonzero(e); P=np.stack([x,y,z-4],1).astype(float); P=np.concatenate([P]*max(1,round(591361/len(P)))); P+=r.uniform(-.5,.5,P.shape)+r.normal(0,noise,P.shape); return np.unique(np.clip(P.round(),[12,12,0],[243,243,127]).astype(int),axis=0),ms,None
def chart(ps,seed):
    """100 x 100 picture: a dark shape on a light slope, with errors"""
    r=np.random.default_rng(seed); t=r.uniform(0,2*np.pi); R=np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]]); q=[(p[0]@R.T,*p[1:]) for p in ps]; N=100; w=np.zeros((400,400),np.uint8)
    for g in svg.mask(q,400,svg.bbox(q),pad=60): w|=g
    a=w.reshape(100,4,100,4).mean((1,3)); return 170-120*a+r.normal(0,8,(N,N))
