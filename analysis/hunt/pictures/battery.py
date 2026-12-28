import sys;sys.path.insert(0,'WORK_FOLDER/hunt/pictures')
from lib import *
W={2:16,3:26,4:69,5:70,6:69,7:78,8:16,9:66,10:65,11:97,13:59,14:26,16:99,17:95}
res=[]
def go(s,name,p,x,df):res.append((p,s,name,x,df))
f=rgb.astype(float);Y=f@[.299,.587,.114];mx=f.max(1);mn=f.min(1);sat=(mx-mn)/np.maximum(mx,1)
hue=np.degrees(np.arctan2(3**.5*(f[:,1]-f[:,2]),2*f[:,0]-f[:,1]-f[:,2]))%360
for s,w in W.items():
    I=np.where(se==s)[0];n=len(I);c=ci[I];sub={'all':c>=0}
    if s==7: sub={'bin':(c>=26)&(np.arange(n)<270),'full':(np.arange(n)>=270)&(c>=0)}
    for sn,ok in sub.items():
        S=f'{s}{sn}'
        J=np.where(ok)[0];C=c[J]
        # colour channels, raw & residual after local mean (±1,±w-1..w+1)
        for nm,v in dict(R=f[I,0],G=f[I,1],B=f[I,2],Y=Y[I],sat=sat[I],hue=hue[I],num=num[I].astype(float)).items():
            for shift in (0,1,-1):
                K=J[(J+shift>=0)&(J+shift<n)];go(S,f'KW {nm} shift{shift}',*kw(c[K],v[K+shift])[::-1][0:1],0,0)
            if nm!='num':
                P=np.pad(v,w+1,mode='reflect');off=[-w-1,-w,1-w,-2,-1,1,2,w-1,w,w+1]
                r=v-np.mean([P[w+1+o:w+1+o+n] for o in off],0)
                go(S,f'KW resid {nm}',kw(C,r[J])[2],0,0);go(S,f'KW |resid| {nm}',kw(C,abs(r[J]))[2],0,0)
        for nm,v in dict(R=rgb[I,0],G=rgb[I,1],B=rgb[I,2],sum=rgb[I].sum(1)).items():
            for m in (2,4,8,10,16,36): go(S,f'chi {nm} mod{m}',cont(C,v[J]%m)[2],0,0)
        d=dot[I]
        go(S,'chi nodot',cont(C,d[J])[2],0,0)
        for nm,v in dict(dx=dx[I],dy=dy[I]).items():
            for sh in (0,1,-1):
                K=J[(J+sh>=0)&(J+sh<n)];K=K[d[K+sh]]
                if len(K)>50:
                    go(S,f'KW {nm} sh{sh}',kw(c[K],v[K+sh])[2],0,0)
                    for m in (2,5,10,36,50): go(S,f'chi {nm} mod{m} sh{sh}',cont(c[K],v[K+sh]%m)[2],0,0)
        K=J[d[J]];q=dy[I]*50+dx[I]
        for m in (2,6,7,8,9,10,16,26,36,37): go(S,f'chi dotidx mod{m}',cont(c[K],q[K]%m)[2],0,0)
        N=num[I]
        for sh in (0,1,-1):
            K=J[(J+sh>=0)&(J+sh<n)]
            for m in list(range(2,41)): go(S,f'chi num mod{m} sh{sh}',cont(c[K],N[K+sh]%m)[2],0,0)
            for p in range(1,6): go(S,f'chi num dec{p} sh{sh}',cont(c[K],N[K+sh]//10**p%10)[2],0,0)
            for p in range(1,4): go(S,f'chi num b36_{p} sh{sh}',cont(c[K],N[K+sh]//36**p%36)[2],0,0)
            go(S,f'chi num digsum sh{sh}',cont(c[K],np.array([sum(map(int,str(z))) for z in N[K+sh]])%36)[2],0,0)
            go(S,f'chi num len sh{sh}',cont(c[K],np.array([len(str(z)) for z in N[K+sh]]))[2],0,0)
        # exact ties to colour/dot of dot itself
        go(S,'KW upload pos',kw(C,J)[2],0,0)
        for m in (2,3,4,5,6,7,8,10,16,25,36,50,w): go(S,f'chi pos mod{m}',cont(C,J%m)[2],0,0)
res.sort(key=lambda r:r[0]);M=len(res);print('tests',M)
for i,r in enumerate(res[:25]):print('%.2e'%r[0],'xM=%.2f'%(r[0]*M),r[1],r[2])
p=np.array([r[0] for r in res]);print('uniformity: frac<0.01 %.4f <0.05 %.4f <0.5 %.3f'%((p<.01).mean(),(p<.05).mean(),(p<.5).mean()))
open(D+'battery_all.txt','w').write('\n'.join('%.3e %s %s'%r[:3] for r in res))
