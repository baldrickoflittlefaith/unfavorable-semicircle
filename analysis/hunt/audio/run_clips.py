import pickle,sys;sys.path.insert(0,'.')
from pf import *
d=pickle.load(open('noise.pkl','rb'))
Bs=[1,2,3,4,5,6,8,10,12,16,20,24,32,48,64,77,96,100,128]
res=[];nt=0
for m,o in d.items():
    if o['label']=='silence':continue
    a=o['a'];ch={'L':a[:,0]}
    if a.shape[1]==2 and np.abs(a[:,0]-a[:,1]).max()>1e-4: ch.update(R=a[:,1],D=a[:,0]-a[:,1])
    best=[]
    for c,x in ch.items():
        nz=np.nonzero(np.abs(x)>2e-3)[0]
        if len(nz)<2000:continue
        x=x[nz[0]:nz[-1]+1]
        for B in Bs:
            for how in(['mean','rms','pp'] if B>1 else ['mean','abs']):
                v=red(x,B,how) ;nt+=1
                if len(v)<800:continue
                s=score(v)
                if s:best.append((s[0],c,B,how,s[1],round(s[2],2),round(s[3],2),round(s[4],2),len(v)))
    best.sort(reverse=True)
    res.append((best[0][0] if best else 0,m[:8],o['label'][:14],o['seasons'],best))
res.sort(key=lambda t:-t[0])
print('tests',nt)
for r in res:
    print(r[1],r[2],r[3],' | '.join('%.0f %s B%d %s w%d r%.2f/%.2f lift%.2f n%d'%b for b in r[4][:4]))
pickle.dump(res,open('clipres.pkl','wb'))
