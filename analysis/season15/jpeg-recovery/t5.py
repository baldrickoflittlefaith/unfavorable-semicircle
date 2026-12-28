from t3 import *
k='d7eb3980';d=setup(k,c0=.2);d['w'][5120:]=0
r=np.load('ref_%s1.npz'%k)['P'][:,:,0].astype(int);lab,sz=regions(r);ref=r.copy()
L=r.copy();L[lab==lab[120,35]]=-1;L[lab==lab[120,80]]=1;L[lab==lab[15,60]]=1;L[lab==lab[2,2]]=0;L[lab==lab[1,50]]=2;L[lab==lab[2,120]]=2
cu=np.load('t3.npz')['L'];scan=[]
for p in range(0,1000):scan.append((anneal(d,L,p,0,1,.1)[0],p))
scan.sort();print('offset scan best',[(round(a),p) for a,p in scan[:8]],'median',round(np.median([a for a,_ in scan])))
R=[]
for p in [q for _,q in scan[:4]]:
    for seed in(1,2):
        e,L2,pad,out,rd,rr=anneal(d,L,p,3000000,2,.25,seed);R.append((e,p,pad,out,L2,rd,rr));print(p,'->',pad,'%.0f'%e,'dc %.0f ref %.0f prior %.0f'%tuple(out[:3]),'corners',L2[2,2],L2[1,50],L2[2,120],flush=True)
R.sort(key=lambda t:t[0]);m=R[0];np.savez('t5.npz',L=m[4],pad=m[2],rd=m[5],rr=m[6],e=m[0]);table(k,m[4],m[2],d,m[5],list(range(0,22))+list(range(100,116)))
c=cu;q=m[4];print('rows 0-109 against caf: equal %.4f within one %.4f'%((c[:110]==q[:110]).mean(),(abs(c-q)[:110]<=1).mean()))
