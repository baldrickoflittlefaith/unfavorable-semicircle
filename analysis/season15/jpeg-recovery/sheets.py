import numpy as np
from PIL import Image
q=np.load('raw2.npz')
def put(a,n):Image.fromarray(np.concatenate([np.pad(v,((0,0),(0,4)),constant_values=128) for v in a],1).astype('u1')[:,:-4]).resize(((132*len(a)-4)*4,512),0).save(n)
for k in('425f50ca','a77b5c54'):put([q[k][:,:,c]*255 for c in range(3)],'results/%s_layers.png'%k)
A=np.load('t3.npz')['L'];B=np.load('t5.npz')['L'].astype(float);f=lambda L:np.clip((L+1)/3*254+1,1,255);b=f(B);b[111:]=np.where((np.add.outer(np.arange(17),np.arange(128))//4)%2,70,150);put([f(A),b],'results/pair_levels.png')
put([np.load('ref_06c77a841.npz')['P'][:,:,0]*255],'results/06c77a84_onebit_clean.png')
print('FF bytes read in a77b5c54',(np.packbits(q['a77b5c54'].ravel())==255).sum())
r=np.load('ref_06c77a841.npz')['P'][:,:,0];g=[(r[:,0]==np.roll(r[:,j],0)).mean() for j in range(128)];h=[(r[0]==r[j]).mean() for j in range(128)]
0 and print('06c77a84 opposite edges agree: left-right %.2f (other column pairs beyond 10 apart: median %.2f max %.2f)'%(g[127],np.median(g[10:118]),max(g[10:118])),'top-bottom %.2f (median %.2f max %.2f)'%(h[127],np.median(h[10:118]),max(h[10:118])))
