import sys; sys.path.insert(0,'.')
from plant import Net
R=[list(map(int,l.split())) for l in open('real.txt')]; d=[r[1] for r in R if r[0]==17]
runs={tuple(d[i:i+7]) for i in range(len(d)-6) if max(d[i:i+7])<10}
print("7-runs in season 17:",len(runs),"; expected by luck per 2,048 draws:",round(2048*len(runs)/1e7,2))
for seed in (145487296,342265453):
    g=Net(seed); L=[g.next(10) for _ in range(20480)]
    hit=[i for i in range(20480-12) if tuple(L[i:i+14:2]) in runs]
    print(seed,"hits per block of 2,048 draws:",[sum(b*2048<=i<(b+1)*2048 for i in hit) for b in range(10)],"first places",hit[:16])
# what a true seed gives, digits at step 2, 35% lost
import random; random.seed(1); g=Net(145487296); f=[]
while len(f)<5367:
    x=g.next(10); g.next(10)
    if random.random()>=.35: f.append(x)
rr={tuple(f[i:i+7]) for i in range(len(f)-6)}; g=Net(145487296); L=[g.next(10) for _ in range(20480)]
hit=[i for i in range(20468) if tuple(L[i:i+14:2]) in rr]; print("planted, for comparison:",[sum(b*2048<=i<(b+1)*2048 for i in hit) for b in range(10)])
