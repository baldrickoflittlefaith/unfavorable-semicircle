exec(open('lt.py').read().split("X=[(o")[0])
import json
exec(open('px.py').read().split("J=[(")[0].replace("exec(open('pf.py').read())",""))
X=[('HARVEST px',np.load('harv_px.npy'))]
m=[v for v in D.values() if 'RESET' in v['files'][0]][0]
X.append(('RESET px1250',pxl(rd(m,0,6000)[:,0],m['sr']/1250)))
for v in D.values():
    if 'BRINE' in v['files'][0]:
        q=rd(v)[:,0]
        X.append((v['files'][0][:9]+' px1250',pxl(q,v['sr']/1250)))
nt=0;H=[]
for n,x in X:
    for q in(.5,.71,1,1.41,2):
        y=bp(np.interp(np.arange(0,len(x)-1,q),np.arange(len(x)),x).astype('f4'))
        for k,t in T.items():
            r=nc(y,t);nt+=1;H.append((round(r[0],2),n,q,k,round(r[1],1)))
H.sort(reverse=True);print('tests',nt,H[:8])
