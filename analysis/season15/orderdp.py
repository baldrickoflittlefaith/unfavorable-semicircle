# best alphabetical (UE4 saves name tables sorted, case-insensitive) assignment of known names to slots; '?' where no known name fits
# usage: orderdp.py noise.pkl prefix enc end slots vocab names_editor fc maxindex sigma
import sys
src=open(__file__.replace('orderdp','rankslots')).read().split("tot=0;hit=0")[0].replace("rankslots","orderdp").replace("orderdp','dump'","orderdp','dump'")
args=sys.argv;sys.argv=args[:7]+[args[8],args[9]];exec(src);sigma=float(args[10]);ed=set(open(args[7]).read().split())
SL=json.load(open(sl));have=set(w for m in by for _,w in by[m])
for w in ed:
    if w not in have:by[len(w)].append((0,w))
C=[]
for p,m in SL:
    W=by[m]
    if not W or p<5:C.append([(None,6.5*6.5*m/(2*sigma**2)+7)]);continue
    M=np.array([[0,m+1,0,0,0]+list(w.encode())+[0] for _,w in W],float);e=((F(M)[:,5:5+m]-s[p:p+m])**2).sum(1)/(2*sigma**2)
    pr=np.array([1.5 if w in ed else 4+np.log1p(r)/2 for r,w in W])   # prior in nats: editor names favoured
    o=np.argsort(e+pr)[:60];C.append([(W[i][1],e[i]+pr[i],np.sqrt(e[i]*2*sigma**2/m)) for i in o]+[(None,6.5*6.5*m/(2*sigma**2)*0+m*1.0+9)])
def run(C):
    key=lambda w:w.lower()
    beam={'' :(0,[])}
    for c in C:
        nb={}
        items=sorted(beam.items());
        for t in c:
            w=t[0]
            for kx,(co,pa) in items:
                if w is None:k2,c2=kx,co+t[1]
                else:
                    if key(w)<kx:continue
                    k2,c2=key(w),co+t[1]
                if k2 not in nb or c2<nb[k2][0]:nb[k2]=(c2,pa+[t])
        beam=dict(sorted(nb.items(),key=lambda q:q[1][0])[:400])
    return min(beam.values(),key=lambda q:q[0])
co,pa=run(C);print('ordered cost',round(co,1),'named',sum(t[0] is not None for t in pa),'of',len(pa))
rng=np.random.default_rng(0);nul=[run([C[i] for i in rng.permutation(len(C))]) for _ in range(20)]
print('slots in random order: cost',np.round([q[0] for q in nul],0).min(),'to',np.round([q[0] for q in nul],0).max(),'named',max(sum(t[0] is not None for t in q[1]) for q in nul))
for (p,m),t in zip(SL,pa):print('%5d %2d %s'%(p,m,'?'*m+'   raw:'+''.join(chr(int(v)) if 32<v<126 else '.' for v in s[p:p+m]) if t[0] is None else '%-38s rms %.1f'%(t[0],t[2])))
