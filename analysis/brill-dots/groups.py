"""python3 -B groups.py REAL.npz ROWS.npz > groups.txt      step 7: the same tests on natural groups of dots
python3 -B groups.py REAL.npz ROWS.npz signal ABCDE > signal.txt   how large a signal they notice, in SIMULATED random dots of which a share is made to follow a rule"""
import sys,numpy as np; from scipy import stats,sparse; from dots import *
g=np.random.default_rng(5); R=np.load(sys.argv[2]); num=R['num']; ch=np.unique(R['char'],return_inverse=True)[1]; N=len(num); Y,U,V=load(sys.argv[1]); v,q,d,b=find(Y); y=d+b[v]
where=np.full(num.max()+2,-1); where[num]=np.arange(N)
def mix(B): 
    p=np.arange(len(B)); 
    for k in range(40): i=np.flatnonzero(B==k); p[i]=i[g.permutation(len(i))]
    return p
def rk(a): t=stats.rankdata(a); return (t-t.mean())/t.std()/len(t)**.5
def battery(sv,sq,sy,SH=1000):
    out=[]; r,c=sq//50,sq%50; n=np.bincount(sv,minlength=N); ok=np.flatnonzero(n); n=n[ok]; K=num[ok]; pos=np.full(N,-1); pos[ok]=np.arange(len(ok)); P=[mix(strata(b,num,ok)) for _ in range(SH)]
    def note(name,x,null,two=True): null=np.asarray(null,float); z=(x-null.mean())/max(null.std(),1e-12); out.append((name,x,null.mean(),null.std(),z,2*stats.norm.sf(abs(z)) if two else stats.norm.sf(z)))
    for name,l,k in (('evenness, squares',r//5*10+c//5,100),('evenness, rows',r,50),('evenness, columns',c,50)): h=np.bincount(l,minlength=k); x=((h-h.mean())**2/h.mean()).sum(); out.append((name,x/(k-1),1,(2/(k-1))**.5,stats.norm.isf(max(stats.chi2.sf(x,k-1),1e-300)),stats.chi2.sf(x,k-1)))
    i=np.flatnonzero(where[K+1]>=0); j=pos[where[K[i]+1]]; i=i[j>=0]; j=j[j>=0]
    G=[(m,np.unique(l,return_inverse=True)[1]) for m,l in (('number mod 10',K%10),('number mod 100',K%100),('number mod 1000',K%1000),('letter',ch[ok]),('picture row',K//1000))]; G=[(m,l,np.bincount(l)) for m,l in G]; C=[('number',rk(K)),('background',rk(b[ok])),('picture column',rk(K%1000))]
    for m,x in (('row',r),('column',c),('shade',sy)):
        w=np.bincount(sv,x,N)[ok]/n; a=rk(w); w=(w-w.mean())/w.std(); f=lambda w,l,k:(np.bincount(l,w)**2/k).sum()
        for t,e in C: note(f'{m} with {t}',a@e,[a[within(K>21001,g) if t=='background' else p]@e for p in P])
        for t,l,k in G: note(f'{m} by {t}',f(w,l,k),[f(w[p],l,k) for p in P],False)
        note(f'{m} with the next video',(w[i]*w[j]).mean(),[(w[p][i]*w[p][j]).mean() for p in P])
    S=np.bincount(pos[sv]*100+r//5*10+c//5,minlength=len(ok)*100).reshape(-1,100).astype(np.float32); L=sparse.csr_matrix((np.ones(len(ok),np.float32),(ch[ok],np.arange(len(ok))))); e=np.asarray(L.sum(1))*S.sum(0)/len(ok); e=np.outer(L@n,S.sum(0))/S.sum(); f=lambda S:((L@S-e)**2/np.maximum(e,1e-9)).sum()
    Q=sparse.csr_matrix(S); fs=lambda p:(((L[:,np.argsort(p)]@Q).toarray()-e)**2/np.maximum(e,1e-9)).sum(); note('letter by square',f(S),[fs(p) for p in P[:300]],False)
    H=sparse.csr_matrix((np.ones(len(sv),np.float32),(pos[sv],sq)),(len(ok),2500)); a=H[i]
    def other(): t=j[g.permutation(len(j))]; k=t!=i; return a[np.flatnonzero(k)].multiply(H[t[k]]).sum()*len(k)/k.sum()
    note('places shared with the next video',a.multiply(H[j]).sum(),[other() for _ in range(min(SH,300))])
    k=np.maximum(np.bincount(sq,minlength=2500),1); z=sy-sy.mean(); f=lambda z:(np.bincount(sq,z,2500)**2/k).sum()/(z@z); note('shade explained by place',f(z),[f(z[within(num[sv]>21001,g)]) for _ in range(SH)],False); return out
near_=b[v]<=90; strong=near_&(y>=110); late=strong&(num[v]>21001); med=lambda x:np.median(x.reshape(N,-1),1)
if len(sys.argv)<4:
    k=b[v]<30; h=np.histogram(y[k],np.arange(32,240,4))[0]; print('SHADES in the darkest videos, steps of 4 from 32:',*h)
    val=[i for i in range(1,len(h)-1) if h[i]*2<h[:i].max() and h[i]*2<h[i+1:].max()]; print('valleys less than half of the peaks on both sides:',val)
    cu=U[v,q//100,q%50//2]-med(U)[v]; cv=V[v,q//100,q%50//2]-med(V)[v]; ln=np.hypot(cu,cv); o=np.lexsort((y,v)); vo=v[o]; last=np.zeros(len(v),bool); first=last.copy(); last[o[np.r_[vo[1:]!=vo[:-1],True]]]=True; first[o[np.r_[True,vo[1:]!=vo[:-1]]]]=True
    M={'1 brightest':near_&last,'2 darkest':near_&first,'3 darker than background':near_&(d<0),'4 no colour left':late&(abs(cu)<1.5)&(abs(cv)<1.5)}
    for t,a,e in (('5 purple, pink',1,1),('6 blue, cyan',1,-1),('7 green',-1,-1),('8 red, orange',-1,1)): M[t]=late&(ln>=4)&(cu*a>0)&(cv*e>0)
    allp=[]
    for t,m in M.items():
        o=battery(v[m],q[m],y[m]); allp+=[(p[5],t,p[0]) for p in o]; m0=near_ if t[0] in '123' else late; vv=v[m0]; mm=m[m0]; yy=y[m0]; ok=np.unique(vv); B=strata(b,num,ok)[np.searchsorted(ok,vv)]; n0=np.bincount(vv,minlength=N)[ok]
        if t[0] in '12': 
            st=np.r_[0,np.cumsum(n0)[:-1]]; ext=np.maximum if t[0]=='1' else np.minimum; o2=np.argsort(vv,kind='stable'); yy=yy[o2]; B=B[o2]; f=lambda y:ext.reduceat(y,st).var(); x=f(yy); null=[f(yy[mix(B)]) for _ in range(1000)]; name='spread of its shade'
        else: f=lambda m:np.bincount(vv,m,N)[ok].var(); x=f(mm); null=[f(mm[mix(B)]) for _ in range(1000)]; name='spread of the count per video'
        z=(x-np.mean(null))/np.std(null); p=2*stats.norm.sf(abs(z)); allp.append((p,t,name)); s=np.bincount(np.bincount(v[m],minlength=N)[ok],minlength=6)/len(ok)*100
        print(f"\nGROUP {t}: {m.sum()} dots; videos with 0, 1, 2, 3, ... of them, %: {' '.join('%.1f'%e for e in s[:9])}\n   {name} {x:.4g}, dealt at random {np.mean(null):.4g} +- {np.std(null):.2g}, chance {p:.3g}")
        for e in sorted(o,key=lambda e:e[5])[:4]: print('   %-36s %.4g luck %.4g +- %.2g z %+.2f chance %.3g'%e)
    allp.sort(); n=len(allp); print(f"\n{n} tests, mark {.05/n:.2g}; under 0.05: {sum(p[0]<.05 for p in allp)}, luck {n*.05:.1f}; under 0.01: {sum(p[0]<.01 for p in allp)}, luck {n*.01:.1f}"); [print('  %.3g %s: %s'%p) for p in allp[:8]]
else:
    dark=np.flatnonzero(b<=90); T=g.integers(0,2500,37); pic=g.integers(110,211,2500).astype(float)
    for rule,text in zip('ABCDE',('place = number mod 2,500','row rises with the number','place copied from the video before','one fixed place for each letter','shade from a fixed picture')):
        if rule not in sys.argv[4]: continue
        g=np.random.default_rng(100+ord(rule))
        for share in (.002,.005,.01,.02,.05,.1,.2,.5):
            seen=[]
            for s in range(10):
                vv=np.repeat(dark,10); qq=g.integers(0,2500,len(vv)); yy=g.integers(0,256,(len(vv),3))@[.299,.587,.114]*219/255+16; k=yy>=110; vv,qq,yy=vv[k],qq[k],yy[k]; h=np.flatnonzero(g.random(len(vv))<share); x=num[vv[h]]
                if rule=='A': qq[h]=x%2500
                if rule=='B': qq[h]=(x*50//(num.max()+1))*50+qq[h]%50
                if rule=='D': qq[h]=T[ch[vv[h]]]
                if rule=='E': yy[h]=pic[qq[h]]
                if rule=='C':
                    st=np.searchsorted(vv,where[x-1]); good=(where[x-1]>=0)&(st<len(vv)); good[good]&=vv[st[good]]==where[x[good]-1]; qq[h[good]]=qq[st[good]]
                o=battery(vv,qq,yy,150); m=min(o,key=lambda e:e[5]); seen.append((m[5]<.05/33,m[0]))
            c=sum(s for s,_ in seen); print(f"{rule} {text}: share {share*100:g}%: seen in {c} of 10 sets",'; '.join(sorted({t for s,t in seen if s})[:3]),flush=True)
            if c>=9: break
