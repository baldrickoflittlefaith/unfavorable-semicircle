import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *; from lm import *
import json,colorsys,time
V={s:[r for r in v] for s,v in by.items()}
A={f's{s}':V[s] for s in(2,3,4,5,8,11,13,14,16)}; A['s7b']=V[7][270:]
A['small']=V[18]+V[19]+V[24]+V[25]
A['all']=[r for s in(2,3,4,5,7,8,11,13,14,16) for r in (V[s][270:] if s==7 else V[s])]
for r in R: r['rgb']=[int(r[k] or 0) for k in 'rgb']
hue=lambda r:colorsys.rgb_to_hsv(*[c/255 for c in r['rgb']])[0]
KEY={'up':None,'title':lambda r:int(r['number']),'titlestr':lambda r:r['number'],'R':lambda r:r['rgb'][0],'G':lambda r:r['rgb'][1],'B':lambda r:r['rgb'][2],'luma':lambda r:sum(r['rgb']),'rgbint':lambda r:r['rgb'],'hue':hue,'id':lambda r:r['youtube_id'],'size':lambda r:0}
del KEY['size']
KEYS='FREEBIRD3 FREEBIRD IAMNOTH IANNOP6 HOMESICK HOMESICKDELOCK STATICINDEF HOMESICKDELOCKSTATICINDEF DELOCK LOCK RELOCK REDLOC REDLOCK KCOLDER MAXTEND MAXTENDMALFORM RETSPLIT MALFORM SAGITTARIUS UNFAVORABLE SEMICIRCLE UNFAVORABLESEMICIRCLE UNFAVORABLESEMI UFSC STABILITORYNEWING THEREISALWAYSMORE VOYAGER GOLDENRECORD WEBDRIVERTORSO ALIEN ALLEN OLDTHOUGHT RESETSTRANGEYD UNTL91517 JALVIN LOVE JALVINSACH BRILL STRANGE KEY OPEN CLOSE 3 10X10'.split()
KEYS+=[k[::-1] for k in KEYS if len(k)>1]
N=0; Etot=[];top=[];perfam=C.Counter()
def tryit(x,q,label,fam):
    global N
    N+=1; perfam[fam]+=1
    s,a,b=best(x,q)
    if s>8: top.append((s-np.log(max(len(x),1)),s,len(x),label,''.join(AL[c] for c in x[max(0,a-3):b][:60])))
def shifts(x,label,fam,full=True):
    for m in ((1,35) if not full else (1,5,7,11,13,17,19,23,25,29,31,35)):
        for k in range(36): tryit((x*m+k)%36,U36,f'{label} *{m}+{k}',fam)
    y=x[x<26]
    for m in ((1,25) if not full else (1,3,5,7,9,11,15,17,19,21,23,25)):
        for k in range(26): tryit((y*m+k)%26,U26,f'{label} letters*{m}+{k}',fam)
t0=time.time()
code=lambda L:np.array([AL.index(r['c']) for r in L if r['c'] in AL],int)
for n,L in A.items():
    for o,kf in KEY.items():
        M=L if kf is None else sorted(L,key=kf)
        x=code(M)
        for d in(1,-1):
            z=x[::d]; lab=f'{n}/{o}/{d}'
            shifts(z,lab,'A order x affine')
            for K in KEYS:
                k=T(K)
                for ph in range(len(k)):
                    s=np.resize(np.roll(k,ph),len(z))
                    tryit((z-s)%36,U36,f'{lab} -{K}@{ph}','B vigenere36'); tryit((z+s)%36,U36,f'{lab} +{K}@{ph}','B vigenere36')
                    if d==1: tryit((s-z)%36,U36,f'{lab} beau {K}@{ph}','B vigenere36')
                if o=='up' and (k<26).all():
                    y=z[z<26]
                    for ph in range(len(k)):
                        s=np.resize(np.roll(k,ph),len(y))
                        for nm,w in(('-',y-s),('+',y+s),('b',s-y)): tryit(w%26,U26,f'{lab} let{nm}{K}@{ph}','C vigenere26')
                if o=='up': # keyed alphabet, then all shifts
                    ka=list(dict.fromkeys(list(k)+list(range(36)))); inv=np.argsort(ka)
                    for sh_ in range(36): tryit((inv[z]+sh_)%36,U36,f'{lab} keyalpha {K}+{sh_}','D keyed alphabet'); 
                    y=z[z<26]; k6=[c for c in k if c<26]; ka=list(dict.fromkeys(k6+list(range(26)))); inv=np.argsort(ka)
                    for sh_ in range(26): tryit((inv[y]+sh_)%26,U26,f'{lab} keyalpha26 {K}+{sh_}','D keyed alphabet')
    print(n,N,round(time.time()-t0),flush=True)
top.sort(reverse=True)
json.dump(dict(N=N,fam=perfam,top=top[:200]),open(S+f'creator/sweep1.json','w'))
print(N,dict(perfam))
for t in top[:12]: print('E=%.3g'%(np.exp(-t[0])*N),t)
