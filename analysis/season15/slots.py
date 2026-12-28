# find name slots in a UE-type name table: 5-byte gaps [NUL,len,0,0,0]; test length byte = letters+1.
# usage: slots.py noise.pkl prefix sign(s8|u8) end out.json
import sys,json,numpy as np
exec(open(__file__.replace('slots','dump')).read().split("if __name__")[0])
pkl,k,enc,end,out=sys.argv[1:6];end=int(end)
a=get(pkl,k)[1600:].astype('f8');st=not(a.shape[1]==1 or abs(a[:,0]-a[:,1]).max()<1e-4)
s=(a.reshape(-1) if st else a[:,0])[:end]*128+(128 if enc=='u8' else 0)
low=s<57
# gap = run of exactly 5 low samples (len byte may exceed for long names)
g=[];i=0
while i<end:
    if low[i]:
        j=i
        while j<end and low[j]:j+=1
        g.append((i,j-i));i=j
    else:i+=1
import collections
print('gap length histogram',collections.Counter(n for _,n in g).most_common(8))
S=[(g[i][0]+5,g[i+1][0]-g[i][0]-5) for i in range(len(g)-1) if g[i][1]==5 and g[i+1][1]>=5]
L=np.array([n for _,n in S]);lb=np.array([s[p-4] for p,_ in S]);oth=np.array([[s[p-5+j] for p,_ in S] for j in(0,1,2,3,4)])
print('slots',len(S),'len range',L.min(),L.max())
c=[np.corrcoef(L,o)[0,1] for o in oth];print('corr(letters, gap byte j=0..4):',np.round(c,3))
rng=np.random.default_rng(0);m=[abs(np.corrcoef(rng.permutation(L),oth[1])[0,1]) for _ in range(100000)]
print('perm p for j=1:',(1+sum(x>=abs(c[1]) for x in m))/100001)
A=np.c_[L,np.ones(len(L))];print('fit len byte = %.2f*letters %+.1f'%tuple(np.linalg.lstsq(A,oth[1],rcond=None)[0]))
json.dump(S,open(out,'w'))
