"""python3 -B figure.py FOLDER : the picture, the dots read off it, and as many dots from real videos"""
import sys,numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from PIL import Image
F=sys.argv[1]; P=np.load(F+'/picture.npz'); z=np.load(F+'/blocks-occ.npz'); K=int(P['occ'].sum()); b=np.unpackbits(z['B'])[:len(z['need'])*2500].reshape(-1,50,50)[-1]
A=np.array(Image.open('sources/web-finds/imgur/BcV2zCW.png').convert('RGB')); s=P['cx'][1]-P['cx'][0]
f,a=plt.subplots(1,3,figsize=(15,5.6),facecolor='white')
a[0].imshow(A,interpolation='nearest'); a[0].set_xlim(P['cx'][0]-s/2,P['cx'][-1]+s/2); a[0].set_ylim(P['cy'][-1]+s/2,P['cy'][0]-s/2); a[0].set_title("MWire's picture, from lost videos")
for x,o,t in ((a[1],P['occ'],f'The {K:,} places read off it'),(a[2],b,f'{K:,} places from {z["need"][-1]} videos we have')):
    r,c=np.nonzero(o); x.scatter(c,r,s=13,color='#1f5fa8',linewidths=0); x.set_xlim(-.5,49.5); x.set_ylim(49.5,-.5); x.set_aspect('equal'); x.set_title(t)
for x in a: x.set_xticks([]); x.set_yticks([])
plt.tight_layout(); plt.savefig(F+'/lost-dots.png',dpi=110)
