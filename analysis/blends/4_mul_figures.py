#!/usr/bin/env python3
"""MUL's figures in the four readings that the colours cannot tell apart: G = 155-g or 155+g, and orange or its negative (blue) as the flat colour.
python3 -I 4_mul_figures.py CAB_MUL_DATA_DIR OUT.png : prints the cells of the figure rows as text and draws rows 18-60, columns 20-46"""
import sys,numpy as np
from PIL import Image
b=np.load(sys.argv[1]+"/meta.npz");c=np.full((4096,3),np.nan);c[b["mn"]]=b["mbg"];c=c.reshape(64,64,3)
def undo(plus):
    R=253-c[...,0];B=c[...,2];G=155+(1 if plus else -1)*c[...,1]; return np.clip(np.stack([R,G,B],-1),0,255)
def pick():
    A,Z=undo(0),undo(1);m=(A[...,0]+A[...,2])/2; return np.where((abs(A[...,1]-m)<=abs(155+c[...,1]-m))[...,None],A,Z)
crop=lambda a:np.nan_to_num(a[18:60,20:46],nan=128)
P=[crop(c),crop(undo(0)),crop(undo(1)),crop(pick()),255-crop(pick())]
row=[]
for p in P: row+=[p,np.full((len(p),2,3),(90,90,90))]
im=np.concatenate(row[:-1],1).clip(0,255).astype(np.uint8);Image.fromarray(im).resize((im.shape[1]*12,im.shape[0]*12),0).save(sys.argv[2])
for lab,p in(("L light blue",(0,98,254)),("D deep blue",(0,10,255)),("G green",(0,88,0))): print(lab,p,int((np.abs(np.nan_to_num(c,nan=-99)-p).max(2)<=8).sum()))
for y in range(18,60):
    s=""
    for x in range(20,46):
        v=c[y,x]; s+="?" if np.isnan(v[0]) else "L" if np.abs(v-(0,98,254)).max()<=8 else "D" if np.abs(v-(0,10,255)).max()<=8 else "G" if np.abs(v-(0,88,0)).max()<=8 else "o" if np.abs(v-(253,155,0)).max()<=8 else "."
    print(y,s)
