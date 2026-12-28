import sys;sys.path.insert(0,'WORK_FOLDER/hunt/pictures')
from lib import *
from collections import defaultdict
W={2:16,3:26,4:69,5:70,6:69,7:78,8:16,9:66,10:65,11:97,13:59,14:26,16:99,17:95}
R=defaultdict(list)
P2=lambda z:2*sf(abs(z))
cls=np.where(ci<0,-1,np.where(ci<26,0,np.where(ci<28,1,2)))
vow=np.where(ci<0,-1,np.isin(ci,[0,4,8,14,20]).astype(int))
def neigh(v,q,shape,lab,s):
    # v per item, cell q: average per cell then neighbour product
    H,L=shape;ok=(q>=0);v=v-v[ok].mean();v=v/v[ok].std();n=np.bincount(q[ok],minlength=H*L);m=np.bincount(q[ok],v[ok],minlength=H*L)
    a=np.where(n>0,m/np.maximum(n,1),np.nan).reshape(H,L)
    # variance ~1/n : weight to unit var
    a=(a*np.sqrt(np.maximum(n,1)).reshape(H,L))
    for nm,(x,y) in dict(h=(a[:,1:],a[:,:-1]),v=(a[1:],a[:-1])).items():
        p=x*y;g=~np.isnan(p);k=g.sum()
        if k>40:R['addr '+lab.split()[0]].append((P2(p[g].sum()/k**.5),s,lab+nm))
for s,w in W.items():
    I=np.where((se==s)&T['ok'])[0]
    if s==7:I=I[270:]
    c=ci[I];n=len(I);f=T['rgb'][I].astype(float);f=(f-f.mean(0));f/=f.std(0)+1e-9;num_=num[I];q=(dy[I]*50+dx[I])*1;d=dot[I]
    lum=f.mean(1);lum=(lum-lum.mean())/lum.std()
    cv=np.where(c>=0,c,0).astype(float);g=c>=0;cv=np.where(g,(cv-cv[g].mean())/cv[g].std(),0)
    # 1 widths x char / class ; block
    for ww in range(2,min(400,n//6)):
        for lab,G in (('char',c),('class',cls[I]),('vowel',vow[I])):
            if len(np.unique(G[g]))<2:continue
            if lab=='char' and g.sum()/ww<8: continue
            R['column '+lab].append((cont(G[g],(np.arange(n)%ww)[g])[2],s,ww))
    pos=np.arange(n);bl=(pos//w*8//(n//w+1))*8+(pos%w)*8//w
    for lab,G in (('char',c),('class',cls[I]),('vowel',vow[I])):
        R['block8x8'].append((cont(G[g],bl[g])[2],s,lab))
    if n>400:
        for k in range(36):
            m=(c==k)
            if 15<m.sum()<g.sum(): R['mask blocks'].append((cont(m[g],((pos//w*4//(n//w+1))*4+(pos%w)*4//w)[g])[2],s,A[k]))
    # 2 shift: similarity to pixel at lag k by char ; 6 same char vs similar colour ; char product vs luminance product
    lm=min(210,n//4)
    for k in list(range(-lm,0))+list(range(1,lm)):
        J=pos[(pos+k>=0)&(pos+k<n)];J=J[g[J]];dd=np.abs(f[J]-f[J+k]).sum(1)
        R['shift-by-char'].append((kw(c[J],dd)[2],s,k))
        if k>0:
            J=J[g[J+k]];dd=np.abs(f[J]-f[J+k]).sum(1);e=(c[J]==c[J+k]).astype(int)
            if e.sum()>10:R['samechar~samecolour'].append((kw(e,dd)[2],s,k))
            r=np.corrcoef(cv[J]*cv[J+k],-dd)[0,1];R['charprod~sim'].append((P2(r*len(J)**.5),s,k))
            xx=lum[J]*cv[J+k];R['char*lum lag'].append((P2(np.corrcoef(lum[J],cv[J+k])[0,1]*len(J)**.5),s,k))
            ds=(c[J]-c[J+k])%36 ;R['chardiff~sim'].append((kw(ds,dd)[2],s,k)) if len(J)>800 else 0
    # 3 reorderings
    b36=c;keys=dict(num=num_,dot=q,dotT=dx[I]*50+dy[I],char=c*10**7+num_,charpos=c*10**7+pos,chardot=c*10**4+q,classnum=cls[I]*10**7+num_,revnum=np.array([int(str(z).zfill(6)[::-1]) for z in num_]),numNoPad=np.array([int(str(z)[::-1]) for z in num_]),nummod=num_%2500*1000+num_//2500,lum=np.lexsort((pos,lum)).argsort())
    for kn,k in keys.items():
        o=np.argsort(k,kind='stable')
        o=o[g[o]]
        if 'dot' in kn:o=o[d[o]]
        for vn,v in dict(lum=lum,cv=cv,r=f[:,0],b=f[:,2],dx=dx[I]-24.5,dy=dy[I]-24.5).items():
            if kn=='lum'and vn in('lum','r','b') or kn in('char','charpos','chardot')and vn=='cv' or 'dot' in kn and vn in('dx','dy'):continue
            if vn in('dx','dy'):v=np.where(d,v,np.nan);v=np.nan_to_num(v-np.nanmean(v))
            v=v[o]-v[o].mean()
            if kn=="classnum" and vn=="cv":continue
            if kn=="charpos" and vn in 'lumrb':continue # natural order retained: picture itself
            for L in (1,2):R['reorder'].append((P2((v[L:]*v[:-L]).sum()/(v**2).sum()*len(v)**.5),s,f'{kn}>{vn} lag{L}'))
    # 4/5 address images
    qd=np.where(d,q,-1)
    for vn,v in dict(lum=lum,cv=cv).items():
        neigh(v,np.where(g,qd,-1),(50,50),f'dotxy {vn}',s)
        if vn=='lum':
            for tr,al in dict(cc=c[:-1]*36+c[1:]).items():
                x=np.where((c[:-1]>=0)&(c[1:]>=0),al,-1)
                neigh(lum[:-1],x,(36,36),'cc lum0',s);neigh(lum[1:],x,(36,36),'cc lum1',s);neigh(lum[2:],x[:-1],(36,36),'cc lum2',s)
            neigh(lum,np.where(g&d,c*50+dx[I],-1),(36,50),'char-dx lum',s);neigh(lum,np.where(g&d,c*50+dy[I],-1),(36,50),'char-dy lum',s)
        neigh(v,np.where(g,num_//10000*100+num_//100%100,-1),(100,100),f'num100x100 {vn}',s)
        neigh(v,np.where(g,(num_%1000)*1,-1),(25,40),f'nummod1000 {vn}',s)
        neigh(v,np.where(g,num_%2500,-1),(50,50),f'nummod2500 {vn}',s)
tot=sum(map(len,R.values()));print('total',tot)
for k,v in sorted(R.items()):
    p=np.array([x[0] for x in v]);v.sort(key=lambda x:x[0])
    print(f'{k:22s} n={len(v):5d} <.01:{(p<.01).mean():.3f} <.05:{(p<.05).mean():.3f}',' '.join('%s/%s:%.1e'%(x[1],x[2],x[0]) for x in v[:4]),' min*n=%.2f'%(v[0][0]*len(v)))
open(D+'b2_all.txt','w').write('\n'.join('%s %.3e %s %s'%((k,)+x) for k,v in R.items() for x in v))
