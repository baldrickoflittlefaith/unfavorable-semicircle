"""Rebuild BROTHER (512*512, one sample per original frame) and the FEND third block. usage: pictures.py P outdir"""
import sys,numpy as np; P,O=sys.argv[1:]; sys.path.insert(0,P+'/analysis/pictures-study')
from unrate import *
from PIL import Image
S=P+'/viewer/composites/series'; b=[]
for i in range(32): p=load([f"{S}/brother-{i}.rgb"]); _,ph,_=fit(p,23); b.append(p[np.r_[True,np.diff(source_index(len(p),23,ph))>0]])
np.concatenate(b)[:512**2].astype(np.uint8).tofile(O+'/brother.rgb')
f=wrap(load([f"{S}/fend-{i}.rgb" for i in range(3)]),297,198*297+4,99).reshape(99,99,3,3).mean(2); Image.fromarray(f.astype(np.uint8)).save(O+'/fend3.png'); print(f.shape)
