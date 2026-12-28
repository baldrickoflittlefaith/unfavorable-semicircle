"""makes both sets of copies. Run from the project folder, S2_TMP set. Writes copies.npz. work/straighten4/all: the layouts that straighten4 writes to S2_TMP/all"""
import sys; D_='./analysis/order-and-copies/t-s4'; sys.path.insert(0,D_)
import new, numpy as np
from lib4 import *
OLD='work/straighten4/all/'
a=new.read_season('analysis/videos.csv','4'); a=a[(len(a)-1800)//2:][:1800]; b=part(colours('4'),1800); assert a.shape==b.shape and (a==b).all(); o={'true':a}
r=np.random.default_rng(1)
for nm,f in (('turned',new.turned),('pieces',new.in_pieces)):
    for k in range(1,21): o[f'CP-{nm}-{k}']=f(a,92,r)
bad=0
for k,n in (('turned',20),('pieces',10),('moved',6)):
    for s in range(1,n+1): y=make_copy(b,k,s,92); z=np.load(OLD+f'4-92-{k}-{s}-{100+s}-0.npz'); bad+=not((y==z['x']).all() and (z['hid']==(folds(1800,100+s)==0)).all()); o[f'CN-{k}-{s}']=y.astype(float)
print('saved copies that differ:',bad); s=np.sort(a.view('f8,f8,f8').ravel()); 
for k,v in o.items(): assert (np.sort(np.ascontiguousarray(v).view('f8,f8,f8').ravel())==s).all(),k
print(len(o)); np.savez_compressed(D_+'/copies.npz',**o)
