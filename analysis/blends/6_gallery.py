#!/usr/bin/env python3
"""Add seasons 16/17 straightened, MUL with the blend undone and MUL's flat figures to the pictures-study gallery, for its share.py.
python3 -I 6_gallery.py GALLERY.npz S16.png S17.png CAB_MUL_DIR OUT.npz"""
import sys,numpy as np
from PIL import Image
g=dict(np.load(sys.argv[1])); keep="LOCK BRINE HARVEST-topleft HARVEST-bottom GOLDEN-tl GOLDEN-tr GOLDEN-bl GOLDEN-br RAPID BROTHER CLEAN BROAD FEND-3 SN-brother SN-rate FULLBRILL CFO GEN PORT RUN NODE STRAND FMI REVI EL COEF LOYAL BERING A574016 LEE CAB".split()
o={k:g[k] for k in keep}
for n,p in(("S16",sys.argv[2]),("S17",sys.argv[3])):
    r=np.asarray(Image.open(p).convert("RGB"))[3::6,627::6].copy();m=(np.abs(r.astype(int)-(255,0,255)).max(2)<9);r[m]=r[~m].mean(0)
    o[n]=np.roll(r,50,1) if 0 else r
z=lambda n:np.asarray(Image.open(sys.argv[4]+"/"+n).convert("RGB"))[7::14,7::14].copy()
N=z("mul-orange-difference-removed.png");m=(N==(255,0,255)).all(2);N[m]=N[~m].mean(0).astype(np.uint8);o["MULN"]=N
F=z("mul-flat-colours-only.png").astype(int);k=(np.abs(F-(0,10,255)).max(2)<5)|(np.abs(F-(0,88,0)).max(2)<5);o["MULbars"]=np.repeat((k*255).astype(np.uint8)[36:58,24:46,None],3,2)
np.savez_compressed(sys.argv[5],**o);print({k:v.shape for k,v in o.items()})
