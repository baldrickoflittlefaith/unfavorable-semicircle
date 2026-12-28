import numpy as np,random,sys
sys.path.insert(0,'.'); from plant import Net
A="0123456789ABCDEFGHIJKLMNOP*QRSTUVWXYZ"
T=np.load("../../analysis/layout/tab.npz")
m=T['season']<99; rows=[]
for n,s,c,x,y,d,ok in zip(*(T[k][m] for k in ('num','season','ch','dx','dy','depth','ok'))):
    c='*' if str(c).startswith('ABCDEF') else str(c)
    l=A.index(c) if len(c)==1 and c in A and s not in (6,9,10,17) else 99
    seen=ok and d>4; rows.append([int(n),l,int(x) if seen else 99,int(y) if seen else 99])
open('pv_real.txt','w').writelines("%d %d %d %d\n"%tuple(r) for r in rows)
random.seed(3)
for share,name in ((.2,'pv_p20.txt'),(.05,'pv_p5.txt')):
    out=[]
    for r in rows:
        r=list(r)
        if random.random()<share:
            g=Net(random.randrange(137000000)*125//8); d=g.next(37),g.next(50),g.next(50); r=[g.next(1000000),d[0] if r[1]<99 else 99,d[1] if r[2]<99 else 99,d[2] if r[3]<99 else 99]
        out.append(r)
    open(name,'w').writelines("%d %d %d %d\n"%tuple(r) for r in out)
print(len(rows))
