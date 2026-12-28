"""widths.py NET : does the evidence of the sweep find the true width (100) of the design pictures? widths 72 to 132, 10, 20, 35% lost"""
from season import *
net=getnet(sys.argv[1]); Ws=(72,80,88,92,96,98,100,102,104,108,112,120,132); T=[]
for nm,l,x,t in sets('design'):
    if nm in ('d00','d02','d04','d06','d08','d10','sphere','page','bering','brill'):
        r=[max(bits(net,x,w,sd)[0] for sd in (1,2)) for w in Ws]; k=int(np.argmax(r)); T.append((l,Ws[k],r[k]-r[Ws.index(100)])); print(nm,l,'best',Ws[k],'true width lower by %.0f bits |'%T[-1][2],' '.join('%d:%.0f'%(w,v-r[k]) for w,v in zip(Ws,r)),flush=True)
for l in (.1,.2,.35): v=[a for a in T if a[0]==l]; print(l,'mean distance of the best width %.1f'%np.mean([abs(a[1]-100) for a in v]),'; drops of the true width',sorted(round(a[2]) for a in v))
print('T = %.0f bits holds the true width in 90%%'%np.sort([a[2] for a in T])[int(np.ceil(.9*len(T)))-1])
