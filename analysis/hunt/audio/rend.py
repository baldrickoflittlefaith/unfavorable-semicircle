import json,sys;sys.path.insert(0,'.')
from pf import *
D=json.load(open('distinct.json'))
def key(sub): return [k for k,v in D.items() if any(sub in f for f in v['files'])][0]
def feat(sub,ch,B,how):
    k=key(sub);a=np.load('feat/%s.npy'%k,mmap_mode='r');mul=B//D[k]['B'];n=len(a)//mul
    g=np.asarray(a[:n*mul,:,{'L':0,'R':1}[ch]]).reshape(n,mul,4)
    return {'mean':lambda:g[:,:,0].mean(1),'rms':lambda:np.sqrt(np.maximum(g[:,:,1].mean(1),0)),'pp':lambda:g[:,:,2].max(1)-g[:,:,3].min(1)}[how]()
def tile(sub,ch,B,how,w,st=0,N=None,rows=400,sc=1,maxw=600):
    v=feat(sub,ch,B,how)[st:];v=v[:N] if N else v
    # local row contrast off; global percentiles
    p=draw(v,w,rows=rows,scale=sc)
    if p.width>maxw:p=p.resize((maxw,p.height))
    return p
def row(ims,name):
    W=sum(i.width+8 for i in ims);s=Image.new('RGB',(W,max(i.height for i in ims)),(90,90,140));q=0
    for i in ims:s.paste(i.convert('RGB'),(q,0));q+=i.width+8
    s.save(name);print(name,s.size)
