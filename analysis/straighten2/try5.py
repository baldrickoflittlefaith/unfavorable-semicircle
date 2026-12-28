from cases import *; from method import *; import time
net=getnet(sys.argv[1]); names=sys.argv[2].split(','); L=[float(v) for v in sys.argv[3].split(',')]; order=sys.argv[4] if len(sys.argv)>4 else 'brill'; f=lambda u:'%.2f/%.2f/%.2f (%.2f) lost %d of %d'%tuple(u); T=[]
for nm,l,x,t in sets('design',(.1,.2,.35),order=order):
    if (nm not in names and names!=['all']) or l not in L: continue
    s=time.time(); p,A,d=everything(net,x,100); g=lambda v:score(v,t,100)[1]; ff,fb=[g(v) for v in d['fronts'][::2]],[g(v) for v in d['fronts'][1::2]]; co=[consensus(Z,100)[0] for Z in (d['fronts'],)]
    u=[np.mean(ff),np.mean(fb),g(co[0]),g(d['first']),np.mean([g(v) for v in d['chains']]),g(p)]; T.append([l]+u); print(nm,l,'front %.2f, back %.2f, consensus of those %.2f, with chains %.2f, last chains %.2f, second round:'%tuple(u[:5]),f(score(p,t,100)),'expects %.2f'%np.nanmean(certainty(p,A,100)),' bits',(d['front bits']).round().astype(int),'%.0fs'%(time.time()-s),flush=True)
T=np.array(T)
for l in L: print('mean',l,(T[T[:,0]==l][:,1:].mean(0)).round(3))
