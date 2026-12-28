import pickle,sys;sys.path.insert(0,'.')
from pf import *
d=pickle.load(open('noise.pkl','rb'))
g=lambda k:[o for m,o in d.items() if m.startswith(k)][0]
def tr(x):
    nz=np.nonzero(np.abs(x)>2e-3)[0];return x[nz[0]:nz[-1]+1],nz[0]
def sheet(items,out,H=None):
    ims=items;W=sum(i.width+10 for i in ims);h=max(i.height for i in ims)
    s=Image.new('L',(W,h),90);x=0
    for i in ims: s.paste(i,(x,0));x+=i.width+10
    s.save(out);print(out,s.size)
its=[]
for k in['b99377a0','caf5ccfe','06c77a84','d7eb3980']:
    x,o=tr(g(k)['a'][:,0]);print(k,o,len(x))
    p=draw(x,48,scale=3);its.append(p)
sheet(its,'brief48.png')
