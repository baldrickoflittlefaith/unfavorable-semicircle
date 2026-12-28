# for every name slot rank all UE names of exactly that length by residual after the codec low-pass; null = same with slot data time-reversed
# usage: rankslots.py noise.pkl prefix enc end slots.json vocab.txt fc maxindex
import sys,json,collections,numpy as np
exec(open(__file__.replace('rankslots','dump')).read().split("if __name__")[0])
pkl,k,enc,end,sl,voc,fc,mx=sys.argv[1:9];end=int(end);fc=float(fc)
a=get(pkl,k)[1600:].astype('f8');st=not(a.shape[1]==1 or abs(a[:,0]-a[:,1]).max()<1e-4);ch=2 if st else 1
s=(a.reshape(-1) if st else a[:,0])[:end+60]*128+(128 if enc=='u8' else 0)
by=collections.defaultdict(list)
for l in open(voc):
    r,w=l.rstrip('\n').split('\t')
    if int(r)<int(mx):by[len(w)].append((int(r),w))
L=12;t=np.arange(-L,L+1);h=np.sinc(fc*t)*fc;h/=h.sum()
def F(X): # rows
    Y=np.zeros_like(X)
    for c in range(ch):
        q=X[:,c::ch];z=np.zeros_like(q);
        for j in range(-L,L+1):
            if abs(j)>=q.shape[1]:continue
            if j>=0:z[:,j:]+=h[j+L]*q[:,:q.shape[1]-j]
            else:z[:,:j]+=h[j+L]*q[:,-j:]
        Y[:,c::ch]=z
    return Y
tot=0;hit=0
for p,m in json.load(open(sl)):
    W=by[m]
    if len(W)<5 or p<5:continue
    M=np.array([[0,m+1,0,0,0]+list(w.encode())+[0] for _,w in W],float)
    Y=F(M)[:,5:5+m]          # context beyond the gaps ignored
    x=s[p:p+m]
    e=np.sqrt(((Y-x)**2).mean(1));o=np.argsort(e)
    Mr=M.copy();Mr[:,5:5+m]=M[:,5:5+m][:,::-1];n=np.sqrt(((F(Mr)[:,5:5+m]-x)**2).mean(1)).min()
    f='**' if e[o[0]]<.8*n and e[o[0]]<.85*e[o[1]] else ('* ' if e[o[0]]<.85*n else '  ')
    print('%5d %2d n=%5d null %5.1f %s'%(p,m,len(W),n,f),' | '.join('%.1f %s'%(e[i],W[i][1]) for i in o[:4]))
