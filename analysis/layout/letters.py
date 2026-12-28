"""python3 -I letters.py tab.npz videos.csv npzdir wordlist : letter tests on the gap-marked layouts, with chance expectations"""
import sys,os,csv,math; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from layout import *
T=load(sys.argv[1]); A='ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789'; ch=np.array([r['char'] for r in csv.DictReader(open(sys.argv[2],newline='')) if r['series']=='unnamed']); se=T['season'][T['season']<99]; assert len(ch)==len(se)
W=100; words=sorted({w.strip().upper() for w in open(sys.argv[4],encoding='latin1') if w.strip().isalpha() and w.strip().isascii()}); words=[w for w in words if len(w)>=4]
extra=['FREEBIRD','LOCK','REDLOCK','DELOCK','HOMESICK','BRILL','BRINE','CIRCLE','UNFAVORABLE']; tests=[]; tot={}
def sf(z): return .5*math.erfc(z/2**.5)
def wh(x,k): return sf(((x/k)**(1/3)-(1-2/(9*k)))/math.sqrt(2/(9*k)))
for s in (16,17,4,5,7,10,6):
    c=np.array([A.find(v) if len(v)==1 else -1 for v in ch[se==s]]); c[:270]=-1 if s==7 else c[:270]; g=np.load(f'{sys.argv[3]}/s{s}_W{W}.npz')['g0']; p=np.arange(len(g))+g; h=p[-1]//W+1; M=np.full(h*W,-1); M[p]=c; M=M.reshape(h,W); ok=c>=0; f=np.bincount(c[ok],minlength=36)/ok.sum(); f2=(f*f).sum(); v2=f2-f2**2+0
    line=[]
    for nm,dy,dx in [('row+1',0,1),('row+2',0,2)]+[(f'{y}down{x:+d}',y,x) for y in (1,2,3) for x in range(-3,4)]:
        a=M[:h-dy,max(0,-dx):W-max(0,dx)]; b=M[dy:,max(0,dx):W+min(0,dx)]; q=(a>=0)&(b>=0); n=q.sum(); m=(a[q]==b[q]).sum(); z=(m-n*f2)/math.sqrt(n*f2*(1-f2)); pv=math.erfc(abs(z)/2**.5); tests.append((pv,s,'equal pair '+nm,f'{m} exp {n*f2:.0f}'))
    x=p[ok]%W; y=p[ok]//W; cc=c[ok]; u,ci=np.unique(cc,return_inverse=True)
    for nm,k in (('column',x),('column/10',x//10),('column mod 2',x%2),('column mod 4',x%4),('column mod 8',x%8),('row',y),('row mod 2',y%2),('diag sum mod 100',(x+y)%W),('checker',(x+y)%2)):
        k=np.unique(k,return_inverse=True)[1]; Oo=np.bincount(ci*(k.max()+1)+k,minlength=len(u)*(k.max()+1)).reshape(len(u),-1); E=Oo.sum(1)[:,None]*Oo.sum(0)/Oo.sum(); X=((Oo-E)**2/E).sum(); df=(Oo.shape[0]-1)*(Oo.shape[1]-1); tests.append((wh(X,df),s,'char vs '+nm,f'chi2 {X:.0f} df {df}'))
    if len(u)<30: continue
    S='.'+A; mk=lambda a:''.join(S[v+1] for v in a); d={}
    d['down']='/'.join(mk(M[:,i]) for i in range(W)); d['down, columns joined']=mk(M.T.ravel())
    d['diag+']='/'.join(mk(np.diagonal(M,o)) for o in range(-h+1,W)); d['diag-']='/'.join(mk(np.diagonal(M[:,::-1],o)) for o in range(-h+1,W)); d['along']=mk(M.ravel()); 
    for nm,t in list(d.items()): d[nm+' reversed']=t[::-1]
    for nm,t in d.items():
        runs=[len(r) for r in t.replace('/','.').split('.')]
        for lo,hi in ((4,4),(5,5),(6,20)):
            ws=[w for w in words if lo<=len(w)<=hi]; e=0
            for L in range(lo,hi+1):
                sl=sum(max(0,r-L+1) for r in runs); e+=sl*sum(np.exp(np.log(f[[A.index(z) for z in w]]).sum()) for w in ws if len(w)==L)
            hit=[w for w in {t[i:i+L] for L in range(lo,min(hi,12)+1) for i in range(len(t)-L+1)}&set(ws)]; a=tot.setdefault((lo),[0,0,[]]); a[0]+=e; a[1]+=len(hit); a[2]+=[(s,nm,w) for w in hit] if lo>4 else []
        for w in extra:
            if w in t: print('project word',s,nm,w)
tests.sort(); N=len(tests); print('tests',N,'smallest p expected about',round(1/N,4)); [print('  p %.4f x%d = %.2f'%(t[0],N,t[0]*N),*t[1:]) for t in tests[:10]]
print('p<0.05:',sum(t[0]<.05 for t in tests),'expected',round(.05*N,1))
for k,a in tot.items(): print('words of length',k if k<6 else '6+','found',a[1],'expected %.1f'%a[0],a[2][:12])
