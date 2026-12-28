import numpy as np,glob,os,itertools
P='PROJECT_FOLDER/viewer/composites/one-offs/'
D={os.path.basename(p)[:-4]:np.fromfile(p,np.uint8).reshape(-1,3) for p in glob.glob(P+'*.rgb')}
D={k:v for k,v in D.items() if len(v)>1000 and len(np.unique(v,axis=0))>5}
D['brine']=np.fromfile(P+'../brine.rgb',np.uint8).reshape(-1,3)
def pk(a,L=1500):
    # clip spikes: rank-ish sign of increments -> robust, chance ~N(0,1)
    d=np.sign(np.diff(a.astype(int).sum(1))).astype(float); d-=d.mean(); n=len(d)
    if d.std()==0:return {}
    m=1<<(2*n-1).bit_length(); ac=np.fft.irfft(np.abs(np.fft.rfft(d,m))**2,m)[:min(L,n//3)]; z=ac/ac[0]*n**.5; return {i:z[i] for i in range(9,len(z)) if z[i]>5.5}
base={k:pk(v[:300000]) for k,v in D.items()}; tries=0;found=[]
ks=list(D)
for a,b in itertools.combinations(ks,2):
    n=min(len(D[a]),len(D[b]),300000); A,B=D[a][:n],D[b][:n]
    for nm,x in (('xor',A^B),('diff',A.astype(int)-B),('prod',A.astype(int)*B),('xor rev',A^B[::-1]),('perm b by a',B[np.argsort(A.astype(int).sum(1),kind='stable')]),('perm a by b',A[np.argsort(B.astype(int).sum(1),kind='stable')])):
        tries+=1; new={i:round(float(z),1) for i,z in pk(x).items() if not any(abs(i-j)<=3 for j in list(base[a])+list(base[b])) and not any(j and min(i%j,j-i%j)<=3 for q in(a,b) for j in sorted(base[q],key=lambda t:-base[q][t])[:3])}
        if new and not nm.startswith('perm'): found.append((max(new.values()),a,b,nm,sorted(new.items(),key=lambda t:-t[1])[:4]))
        elif new: found.append((max(new.values()),a,b,nm,sorted(new.items(),key=lambda t:-t[1])[:4]))
print(len(ks),'videos',tries,'combinations'); found.sort(key=lambda t:-t[0])
for f in found[:14]: print(f)
