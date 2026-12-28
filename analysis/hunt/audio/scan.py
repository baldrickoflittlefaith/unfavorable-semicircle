# windows over block features of every distinct long soundtrack
import json,sys;sys.path.insert(0,'.')
from pf import *
D=json.load(open('distinct.json'))
part,tot=int(sys.argv[1]),int(sys.argv[2])
ks=sorted(D,key=lambda k:-D[k]['n']);out=[];nt=0
for k in ks[part::tot]:
    m=D[k];a=np.load('feat/%s.npy'%k);B0=m['B']
    chs={'L':a[:,:,0]}
    if m['ch']==2 and np.abs(a[:,0,0]-a[:,0,1]).max()>1e-3: chs['R']=a[:,:,1]
    best=[]
    for c,f in chs.items():
        x2=f if 0 else None
        for mul in(1,2,3,4,6,8,10,12,16,24,32,48,64,96,128,256):
            n=len(f)//mul
            if n<600:continue
            g=f[:n*mul].reshape(n,mul,4)
            F={'mean':g[:,:,0].mean(1),'rms':np.sqrt(np.maximum(g[:,:,1].mean(1),0)),'pp':g[:,:,2].max(1)-g[:,:,3].min(1)}
            for how,v in F.items():
                for W in(4096,32768):
                    if W>n*1.5 and W!=4096:continue
                    st=max(W//2,(n//60)) # at most ~60 windows
                    for i in range(0,max(1,n-W//2),st):
                        w=v[i:i+W]
                        if w.std()<1e-4:continue
                        r=score(w,20,1000);nt+=1
                        if r and r[0]>8 and r[4]>.15 and r[2]>.25: best.append((float(r[0]*(1)),c,B0*mul,how,W,i,int(r[1]),float(r[2]),float(r[3]),float(r[4])))
    out.append((k,m['files'][0],best));print(m['files'][0][:28],len(best),flush=True)
json.dump((nt,out),open('scan%d.json'%part,'w'),ensure_ascii=False);print('tests',nt)
