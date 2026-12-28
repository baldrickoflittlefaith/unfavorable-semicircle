# joint ML spelling of one unknown string heard at several places: own.py clip L pos[:prefix[:suffix]] ... ; pos = byte offset of length field
import sys,numpy as np;sys.path.insert(0,'.')
import clips as C
k,L=sys.argv[1],int(sys.argv[2]);enc,ch=C.CL[k];h=np.load('firbase.npy')*1.;S=C.load()[k]*128;T=C.TAB[enc]*128
CH=np.array([ord(c) for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_ ']) if len(sys.argv)<99 else 0
pr=np.array([ -2.6 if chr(c).islower() else -4.2 for c in CH])
cop=[]
for a in sys.argv[3:]:
    q=a.split(':');p=int(q[0]);pre=q[1] if len(q)>1 else '';suf=q[2] if len(q)>2 else ''
    n=len(pre)+L+len(suf);base=np.full(p+n+60,105);base[p-1:p+4]=[0,n+1,0,0,0];b=p+4
    base[b:b+len(pre)]=list(pre.encode());e=b+len(pre)+L;base[e:e+len(suf)]=list(suf.encode());base[e+len(suf):e+len(suf)+5]=[0,14,0,0,0]
    cop.append((b+len(pre),T[base]))
R=6
beam=[((),0.)];sg=float(__import__('os').environ.get('SG','6'))
# iterative: coordinate ascent from many starts + beam
def full(s):
    t=0
    for o,B in cop:
        B=B.copy();B[o:o+L]=T[s];lo,hi=o-3,o+L+3
        y=np.zeros(hi-lo)
        for j in range(-R,R+1):y+=h[12+j]*B[lo-j*ch:hi-j*ch]
        t+=((S[lo:hi]-y)**2).sum()
    return -t/(2*sg*sg)
rng=np.random.default_rng(0);res={}
for st in range(40):
    s=rng.choice(CH,L)
    if st==0:s=np.full(L,105)
    f=full(s)+sum(pr[np.searchsorted(CH,c) if False else list(CH).index(c)] for c in s)
    for sweep in range(12):
        ch_=False
        for i in rng.permutation(L):
            # exact 1-coordinate gains
            best=(f,s[i])
            for c,p in zip(CH,pr):
                if c==s[i]:continue
                o=s[i];s[i]=c;g=full(s)+pr[[list(CH).index(x) for x in s]].sum();s[i]=o
                if g>best[0]+1e-9:best=(g,c)
            if best[1]!=s[i]:s[i]=best[1];f=best[0];ch_=True
        if not ch_:break
    res[''.join(map(chr,s))]=f
    if st>=int(__import__('os').environ.get('ST','5')):break
for w,f in sorted(res.items(),key=lambda t:-t[1])[:5]:print(w,round(f,1))
