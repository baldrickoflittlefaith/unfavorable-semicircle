#!/usr/bin/env python3
"""Draw the grids: python3 -I 6_pictures.py CAB.csv MUL.csv OUT_DIR"""
import sys,csv,numpy as np
from PIL import Image
o=sys.argv[3]
def load(f,W):
    g=np.full((W*W,3),-1);l=np.full(W*W,-1);k=l.copy()
    for r in csv.DictReader(open(f)):
        i=int(r["number"]);g[i]=[int(r[c]) for c in("red","green","blue")];k[i]=ord(r["sound"])-65;l[i]=int(r["hex"],16) if r["hex"] else 0
    return g.reshape(W,W,3),l.reshape(W,W),k.reshape(W,W)
def save(a,n,s): Image.fromarray(np.kron(a.astype(np.uint8),np.ones((s,s,1),np.uint8))).save(f"{o}/{n}.png")
hue=np.array([[230,60,60],[60,120,230],[70,180,80],[240,200,50],[150,70,190],[40,190,190],[30,30,30]])
for nm,f,W,s in(("cab",sys.argv[1],32,24),("mul",sys.argv[2],64,14)):
    g,l,k=load(f,W);miss=l<0;c=g.copy();c[miss]=(255,0,255) if nm=="mul" else (230,60,60);save(c,nm+"-colour",s)
    vals=[ord(x) for x in "sequnc"]+[0];v=np.zeros((W,W,3));v[:]=255
    for i,x in enumerate(vals): v[l==x]=hue[i]
    planes=[v]+[np.where(miss[...,None],(200,200,200),np.repeat((((l>>b)&1)*255)[...,None],3,2)) for b in(0,1,2,4)]   # bits 3, 5, 6, 7 are constant for these letters
    pad=np.full((W,2,3),(255,0,0));row=[]
    for p in planes: row+=[p,pad]
    save(np.concatenate(row[:-1],1),nm+"-letters-and-bits-0-1-2-4",s//2 if W==32 else 6)
    if nm=="mul":
        g=g.clip(0,255);R=(253-g[...,0]).clip(0,255);B=g[...,2];a=155-g[...,1];b=155+g[...,1];m=(R+B)/2+7
        G=np.where((b>255)|(abs(a-m)<=abs(b-m)),a,b).clip(0,255);N=np.stack([R,G,B],-1);N[miss]=(255,0,255);save(N,"mul-orange-difference-removed",s)
        fig=np.full((W,W,3),(235,235,235))
        for p in((0,98,254),(0,10,255),(0,88,0)):fig[np.abs(g-p).max(2)<=3]=p
        fig[miss]=(255,200,255);save(fig,"mul-flat-colours-only",s)
