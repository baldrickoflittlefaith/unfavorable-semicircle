"""python3 -B after.py FOLDER : three things looked at AFTER the results, to explain them. No marks."""
import sys,csv,numpy as np
from PIL import Image
from scipy import ndimage as nd
F=sys.argv[1]; P=np.load(F+'/picture.npz'); o=P['occ']; s=P['sure']; R=np.load(F+'/real.npz')
for n,x in (('all',o),('sure',s)): print(n,'top row',x[0].sum(),'bottom row',x[-1].sum(),'left column',x[:,0].sum(),'right column',x[:,-1].sum(),'| an even spread gives %.1f each'%(x.sum()/50),'| inside the border %d of 2304 cells'%x[1:-1,1:-1].sum())
c=np.bincount(R['cell'],minlength=2500).reshape(50,50); print('real dots: top %d bottom %d left %d right %d, even %.0f'%(c[0].sum(),c[-1].sum(),c[:,0].sum(),c[:,-1].sum(),c.sum()/50))
D=[r for r in csv.DictReader(open(F+'/lost-dots.csv'))]; e=lambda r:r['column'] in('0','49') or r['row'] in('0','49'); a=np.array([int(r['bright_pixels']) for r in D]); b=np.array([e(r) for r in D]); print('share of read cells that are sure: border %.2f, inside %.2f'%((a[b]>=9).mean(),(a[~b]>=9).mean()))
sat=np.array([max(int(r[k]) for k in('red','green','blue'))-min(int(r[k]) for k in('red','green','blue')) for r in D]); print('cells whose centre is nearly grey (channels within 20): %d of %d'%((sat<=20).sum(),len(D)))
G=np.array(Image.open('sources/web-finds/imgur/BcV2zCW.png').convert('RGB')).max(2).astype(int); G[:2]=0; G[294:]=0; L,n=nd.label(G>60); com=np.array(nd.center_of_mass(G>60,L,range(1,n+1))); sl=nd.find_objects(L); g=P['cx'][1]-P['cx'][0]
u=(com[:,1]-P['cx'][0])/g; v=(com[:,0]-P['cy'][0])/g; ok=(abs(u-u.round())<.25)&(abs(v-v.round())<.25); one=np.array([max(q[0].stop-q[0].start,q[1].stop-q[1].start)<=8 for q in sl]); print('blobs no wider or taller than 8 pixels:',one.sum(),'near a cell centre %.3f'%ok[one].mean(),'; larger, joined ones:',(~one).sum(),'near %.3f'%ok[~one].mean())
k=R['count']; m=min(10,k.max()); print('videos with over 10 dots %d of %d'%((k>10).sum(),len(k)))
