import sys;sys.path.insert(0,sys.argv[1]);sys.argv=[sys.argv[0],sys.argv[1],'none']
exec(open(sys.argv[1]+'/dictrun.py').read().split("mode=sys.argv[2]")[0])
K='58MUFQHDNZOLATK3GXSI9J7RBVW642YPEC'
n=0
for ka in(K+'01',K+'10','10'+K,'01'+K):
  t=np.array([ka.index(c) for c in AL]+[-1,-1]);t2=np.array([AL.index(c) for c in ka]+[-1,-1])
  for nm,T in(('enc',t),('dec',t2)):
    for sh in range(36):
      T2=np.where(T<0,-1,(T+sh)%36)
      for d in(1,-1):test('%s %s %d %d'%(ka[:3],nm,sh,d),ap(T2,O[0][1])[::d])
  k=np.array([AL.index(c) for c in ka])
  for s in seasL:
    x=uc[us==s];kk=k[np.arange(len(x))%36]
    for y in((x-kk)%36,(kk-x)%36,(x+kk)%36):test('vig',np.where((x<0)|(x==36),-1,y))
print(len(log),[(L,tot[L],round(exp[L],2)) for L in range(5,10)],best)
