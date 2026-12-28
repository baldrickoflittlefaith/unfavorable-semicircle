# same as orderdp but for clips whose file was read as 16-bit little-endian: one sample = 2 bytes, so mostly every second letter is heard
# usage: s16names.py noise.pkl prefix endsample vocab names_editor fc maxindex sigma
import sys,collections,numpy as np
exec(open(__file__.replace('s16names','dump')).read().split("if __name__")[0])
pkl,k,end,voc,edf,fc,mx,sigma=sys.argv[1:9];end=int(end);fc=float(fc);sigma=float(sigma)
s=get(pkl,k)[1600:,0].astype('f8')*128;low=s<52
g=[];i=0
while i<end:
    if low[i]:
        j=i
        while low[j]:j+=1
        g.append((i,j-i));i=j
    else:i+=1
print('gaps',collections.Counter(n for _,n in g).most_common(6))
# byte address of sample i's high byte = 2i+1. gap of 2 samples: hi bytes = (len,0) -> NUL at 2i ; gap of 3: hi=(NUL,0,0) -> NUL at 2i+1
SL=[]
nul=[(2*i if n==2 else 2*i+1) if n in(2,3) else None for i,n in g]
for a,b in zip(nul,nul[1:]):
    if a is not None and b is not None:SL.append((a+5,b-a-5))
print('slots',len(SL),'letters',min(n for _,n in SL),max(n for _,n in SL))
ed=set(open(edf).read().split());by=collections.defaultdict(dict)
for l in open(voc):
    r,w=l.rstrip('\n').split('\t')
    if int(r)<int(mx):by[len(w)][w]=int(r)
for w in ed:by[len(w)][w]=0
L=12;t=np.arange(-L,L+1);h=np.sinc(fc*t)*fc;h/=h.sum()
C=[]
for p,m in SL:
    W=list(by[m].items())
    if not W or p<8:C.append([(None,m*.5+9)]);continue
    M=np.array([[0,m+1,0,0,0]+list(w.encode())+[0,12,0,0,0] for w,_ in W],float);q=p-5
    if q%2:M=np.c_[np.full(len(W),100.),M];q-=1
    if M.shape[1]%2:M=np.c_[M,np.full(len(W),70.)]
    Y=M[:,1::2]+M[:,::2]/256;Z=np.zeros_like(Y);n=Y.shape[1]
    for j in range(-L,L+1):
        if abs(j)>=n:continue
        if j>=0:Z[:,j:]+=h[j+L]*Y[:,:n-j]
        else:Z[:,:j]+=h[j+L]*Y[:,-j:]
    i0=(p-1)//2-q//2+0;i1=(p+m)//2-q//2;a=q//2
    e=((Z[:,i0:i1]-s[a+i0:a+i1])**2).sum(1)/(2*sigma**2)
    pr=np.array([1.5 if w in ed else 4+np.log1p(r)/2 for w,r in W]);o=np.argsort(e+pr)[:60]
    C.append([(W[i][0],e[i]+pr[i],np.sqrt(e[i]*2*sigma**2/(i1-i0))) for i in o]+[(None,m*.5+9)])
def run(C):
    beam={'':(0,[])}
    for c in C:
        nb={}
        for t in c:
            for kx,(co,pa) in beam.items():
                if t[0] is None:k2=kx
                elif t[0].lower()<kx:continue
                else:k2=t[0].lower()
                c2=co+t[1]
                if k2 not in nb or c2<nb[k2][0]:nb[k2]=(c2,pa+[t])
        beam=dict(sorted(nb.items(),key=lambda q:q[1][0])[:400])
    return min(beam.values(),key=lambda q:q[0])
co,pa=run(C);print('ordered cost',round(co,1),'named',sum(t[0] is not None for t in pa),'of',len(pa))
rng=np.random.default_rng(0);nu=[run([C[i] for i in rng.permutation(len(C))]) for _ in range(20)]
print('slots in random order: cost %.0f to %.0f, named max %d'%(min(q[0] for q in nu),max(q[0] for q in nu),max(sum(t[0] is not None for t in q[1]) for q in nu)))
for (p,m),t in zip(SL,pa):print('%5d %2d %s'%(p,m,'?'*m if t[0] is None else '%-38s rms %.1f'%(t[0],t[2])))
