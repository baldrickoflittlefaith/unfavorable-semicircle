#!/usr/bin/env python3
"""Clip colours (1_clip_colours.py) to RGB arrays and a numbered picture. python3 -I 7_clip_pictures.py CLIPS.npz WIDTH OUT.png OUT_RGB.npz [zoom]
Missing numbers are dull red. RGB is BT.601 limited range, unrounded and unclipped values are clipped at 0..255."""
import sys,re,numpy as np
from PIL import Image
z=np.load(sys.argv[1]);y,u,v=z["border"].T;W=int(sys.argv[2]);k=int(sys.argv[5]) if len(sys.argv)>5 else 6
Y=(y-16)*255/219;U=(u-128)*255/224;V=(v-128)*255/224
rgb=np.clip(np.stack([Y+1.402*V,Y-.344136*U-.714136*V,Y+1.772*U],1),0,255)
n=np.array([int(re.findall(r"\d+",s)[0]) for s in z["stem"]]);np.savez_compressed(sys.argv[4],n=n,rgb=rgb)
if W:
    a=np.full((-(-(n.max()+1)//W)*W,3),(200,60,60.));a[n]=rgb;a=a.reshape(-1,W,3).round().astype(np.uint8);Image.fromarray(np.kron(a,np.ones((k,k,1),np.uint8))).save(sys.argv[3]);print(a.shape,len(n),"clips")
