"""the strict program on CP, and again on the true order and turned 3. Run from the project folder, S2_TMP set. Never writes the project's table"""
import sys; D_='./analysis/order-and-copies/t-s4'
from lib4 import *
Z=np.load(D_+'/copies.npz'); net=getnet('analysis/straighten2/weights/net.pt'); os.makedirs(D_+'/n',exist_ok=True); done_=set(l.split('\t')[0] for l in open(D_+'/n.tsv')) if os.path.exists(D_+'/n.tsv') else set()
J=[('true',1),('CN-turned-3',103)]+[(k,201+i) for i,k in enumerate(v for v in Z.files if v.startswith('CP'))]
for k,c in J:
    if k in done_: continue
    t=time.time(); y=np.ascontiguousarray(Z[k],np.float32); hid=folds(1800,c)==0; p,A,d=everything(net,y,92,hid=hid,seed=10*c+1); i,u,v=pairs(y,p,92,hid)
    np.savez_compressed(f'{D_}/n/{k}.npz',x=y,pos=p,hid=hid); open(D_+'/n.tsv','a').write(f'{k}\t{c}\t{1-u.sum()/v.sum():.4f}\t{shape(y,p,92,hid):.4f}\t{p[-1]+1-1800}\t{time.time()-t:.0f}\n')
