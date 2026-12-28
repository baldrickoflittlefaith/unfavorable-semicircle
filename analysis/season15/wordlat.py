# compose a slot's text from CamelCase words (word lattice, N-best) and rescore through the low-pass. 8-bit clips only.
# usage: wordlat.py noise.pkl prefix enc slots vocab names_editor fc  slotpos[:prefix[:suffix]] ...
import sys,json,re,collections,math,heapq,numpy as np
exec(open(__file__.replace('wordlat','dump')).read().split("if __name__")[0])
pkl,k,enc,sl,voc,edf,fc=sys.argv[1:8];fc=float(fc)
a=get(pkl,k)[1600:].astype('f8');st=not(a.shape[1]==1 or abs(a[:,0]-a[:,1]).max()<1e-4);ch=2 if st else 1
s=(a.reshape(-1) if st else a[:,0])[:20000]*128+(128 if enc=='u8' else 0)
SL=dict(map(tuple,json.load(open(sl))))
C=collections.Counter()
tok=lambda w:re.findall(r'[A-Z][a-z]+|[A-Z]+(?![a-z])|[a-z]+|\d+|_+',w)
for l in open(voc):
    r,w=l.rstrip('\n').split('\t')
    for t in tok(w):C[t]+=1/(1+int(r)/30000)
for w in open(edf).read().split():
    for t in tok(w):C[t]+=3
tot=sum(C.values());by=collections.defaultdict(list)
for w,c in C.items():
    if c>1.5 and len(w)<16:by[len(w)].append((w,-math.log(c/tot)))
BY={m:(np.array([list(w.encode()) for w,_ in v],float),np.array([c for _,c in v]),[w for w,_ in v]) for m,v in by.items()}
L=12;t=np.arange(-L,L+1);h=np.sinc(fc*t)*fc;h/=h.sum()
def F(M):
    Y=np.zeros_like(M)
    for c in range(ch):
        q=M[:,c::ch];z=np.zeros_like(q)
        for j in range(-L,L+1):
            if abs(j)>=q.shape[1]:continue
            if j>=0:z[:,j:]+=h[j+L]*q[:,:q.shape[1]-j]
            else:z[:,:j]+=h[j+L]*q[:,-j:]
        Y[:,c::ch]=z
    return Y
for arg in sys.argv[8:]:
    q=arg.split(':');p=int(q[0]);pre=q[1] if len(q)>1 else '';suf=q[2] if len(q)>2 else '';m=SL[p]
    # remove known context first: ideal response of gaps
    x=s[p:p+m];n=m-len(suf);s1=9.
    N=[[] for _ in range(n+1)];N[len(pre)]=[(0.,pre)]
    for i in range(len(pre),n):
        if not N[i]:continue
        N[i]=heapq.nsmallest(1500,N[i])
        for g,(M,c,W) in BY.items():
            if i+g>n:continue
            e=((M-x[i:i+g])**2).sum(1)/(2*s1*s1)+c+.0
            for j in np.argsort(e)[:250]:
                for co,w in N[i][:300]:N[i+g].append((co+e[j],w+W[j]))
    F_=heapq.nsmallest(40000,N[n]);T=sorted(set(w+suf for _,w in F_));pr={}
    for co,w in F_:
        w+=suf;pr[w]=min(pr.get(w,1e9),co-(((np.frombuffer(w.encode(),'u1')-x)[len(pre):n]**2).sum()/(2*s1*s1)))
    M=np.array([[100]*8+[0,m+1,0,0,0]+list(w.encode())+[0,15,0,0,0]+[95]*8 for w in T],float)
    r=((F(M)[:,13:13+m]-x)**2);rm=np.sqrt(r.mean(1));sc=r.sum(1)/(2*25)+np.array([pr[w] for w in T])
    print(p,m,'candidates',len(T))
    for i in np.argsort(sc)[:12]:print('    %.1f  rms %.1f  %s'%(sc[i],rm[i],T[i]))
