import numpy as np,collections
F=[np.fromfile(f'viewer/composites/series/fend-{i}.rgb','u1').reshape(-1,3).astype(float) for i in range(20)]
c2=collections.Counter(); c0=collections.Counter(); per=[]
for v,f in enumerate(F):
    s=np.abs(f[1:]-f[:-1]).max(1); j=np.flatnonzero(s>60)+1; a=collections.Counter(((50000*v+j-2)%3).tolist()); c2+=a; per.append((v,len(j),a.most_common(1)[0] if len(j) else None))
print('jumps over 60 levels, place in the joined list counted from frame 2 of each file, modulo 3:',dict(c2)); print(per)
# at the border: the first entry of file v+1. If two frames at the start are surplus, a group cut by the border holds the last frames of v and frames 2.. of v+1
print('list from frame 2: the first group begins at place 0 =',c2.most_common(1)[0][0]==0)
for v in (7,8,10,12): print(v,F[v][-4:].astype(int).tolist(),'|',v+1,F[v+1][:7].astype(int).tolist(),'| place of first frame in its group',(50000*(v+1))%3)
