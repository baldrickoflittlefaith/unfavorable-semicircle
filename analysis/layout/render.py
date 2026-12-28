"""python3 -I render.py tab.npz outdir season W G q s2frac naive_width... : gap-marked picture beside plain wraps"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from layout import *
from PIL import Image
T=load(sys.argv[1]); o=sys.argv[2]; s,W,G=map(int,sys.argv[3:6]); q,m=map(float,sys.argv[6:8]); rgb=T['rgb'][T['season']==s].astype(float); n=len(rgb)
v=((rgb-rgb.mean(0))**2).sum(1).mean()/2
g,g0,c=align(rgb,W,G,q=q,s2=v*m,K=4); print('season',s,'W',W,'cost',[round(x) for x in c],'lost fwd/ref',g0[-1],g[-1]); print('gap total every 500',g0[::500].tolist(),g[::500].tolist())
np.savez_compressed(f'{o}/s{s}_W{W}.npz',g=g,g0=g0)
ims=[picture(rgb,np.zeros(n,int),int(w)) for w in sys.argv[8:]]+[picture(rgb,g0,W),picture(rgb,g,W)]
k=max(1,min(8,1000//max(i.shape[0] for i in ims))); C=Image.new('RGB',(sum(i.shape[1]*k+10 for i in ims),max(i.shape[0] for i in ims)*k),(0,160,0)); x=0
for i in ims: C.paste(Image.fromarray(i).resize((i.shape[1]*k,i.shape[0]*k),0),(x,0)); x+=i.shape[1]*k+10
C.save(f'{o}/s{s}_W{W}.png')
