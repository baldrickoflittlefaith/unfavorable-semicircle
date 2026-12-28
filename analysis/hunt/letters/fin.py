import sys;sys.path.insert(0,sys.argv[1])
from common import *
from math import *
i=np.where(us==11)[0];blk=(rgb[i].sum(1)==0);k=2;ex=0
for b in blk:
  if b:k+=1
  else:ex+=(37-k)/37
q=35/ex;print('non-black slots',(~blk).sum(),'black attempts per other video',round(q,3),'attempted black ~',round(q*(~blk).sum()),'kept 35; se ~',round(q*(~blk).sum()/sqrt(35)))
print('ln P(35 distinct of 35, 37 symbols)',lgamma(38)-lgamma(3)-35*log(37),'p',exp(lgamma(38)-lgamma(3)-35*log(37)),'P(missing = exactly 0,1)',1/comb(37,2))
print('first/second half blacks',blk[:205].sum(),blk[205:].sum())
# expected losses elsewhere: same colour+char pairs /2500 dot cells
for s in range(2,18):
  G=collections.Counter((tuple(rgb[a]),int(uc[a])) for a in np.where((us==s)&(uc>=0))[0]);print(s,round(sum(v*(v-1)/2 for v in G.values())/2500,1),end='; ')
print()
# per-video time seeds
t=ut.astype(np.uint64);best=[]
n=0;chn=full=np.isin(us,[4,5,7,16])&(uc>=0)&(uc<36);chn[17500:17770]=False;tc=t[chn];cc=uc[chn]
for d in range(-3600,3601):
  s=t+np.uint64(d+2**32)
  o={'ansi15':(s*np.uint64(1103515245)+np.uint64(12345))>>np.uint64(16)&np.uint64(32767)}
  g31=(s*np.uint64(1103515245)+np.uint64(12345))&np.uint64(2**31-1);ms=((s&np.uint64(2**32-1))*np.uint64(214013)+np.uint64(2531011))&np.uint64(2**32-1);ms2=(ms*np.uint64(214013)+np.uint64(2531011))
  a=ms>>np.uint64(16)&np.uint64(32767);b=ms2>>np.uint64(16)&np.uint64(32767);ps=(s&np.uint64(2**32-1))*np.uint64(16807)%np.uint64(2147483647);jv=((((s*np.uint64(1000))^np.uint64(0x5DEECE66D))*np.uint64(0x5DEECE66D)+np.uint64(11))&np.uint64(2**48-1))>>np.uint64(17)
  for nm,v in(('ansi31',g31),('msvc2',a<<np.uint64(15)|b),('minstd',ps),('javaMs',jv)):
    best.append(((v%np.uint64(10**6)==un.astype(np.uint64)).sum(),nm,d));n+=1
  for nm,v in(('ansi31',g31),('ansi15',o['ansi15']),('msvc',a),('minstd',ps),('javaMs',jv)):
    w=v[chn]%np.uint64(36)
    for off in(0,10):
      m=(w==(cc+off)%36).sum();best.append(((m-len(cc)/36)/sqrt(len(cc)/36*35/36)/100,'char '+nm+str(off),d));n+=1
T=[b for b in best if b[1][:4]!='char'];Cc=[b for b in best if b[1][:4]=='char']
print('time-seeded title: best matches of 48259',max(T),'expected 0.048 each, tries',len(T));m=max(Cc);print('time-seeded char: best z',m[0]*100,m[1:],'tries',len(Cc),'chance p',len(Cc)*.5*erfc(m[0]*100/sqrt(2)))
