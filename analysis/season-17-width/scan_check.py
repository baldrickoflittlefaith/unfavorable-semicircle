"""scan_check.py PART PARTS : does a quick pass find good widths? The first step alone (bits() of straighten2/season.py, one pass, the hidden fifth unseen) for the lists of free-width, whose scores at eight widths are stored. Writes S2_TMP/scan-check-PART.tsv"""
import sys; a=sys.argv[:]; sys.argv=a[:1]; sys.path.insert(0,'analysis/free-width')
from free import *
k,n=int(a[1]),int(a[2]); net=getnet('analysis/straighten2/weights/net.pt'); L=[]
for S in ('5','7b','16'):
    x=part(colours(S),N); L+=[(S,x,'true',0,1)]+[(S,x,kd,sd,100+sd) for kd,sd in mixed(KIND)]+[(f'{S}-{m}{j}',part(f(S,j),N),'true',0,1) for j in range(1,5) for m,f in (('known',known5),('slow',slow))]
out=T2+f'/scan-check-{k}.tsv'; have={tuple(l.split('\t')[:4]) for l in open(out)} if os.path.exists(out) else set()
for i,(S,x,kd,sd,c) in enumerate(L):
    if i%n!=k: continue
    y=make_copy(x,kd,sd,100); hid=folds(len(y),c)==0
    for W in WS:
        if (S,kd,str(sd),str(W)) in have: continue
        s=time.time(); b=bits(net,y,W,1,hid=hid)[0]; open(out,'a').write(f'{S}\t{kd}\t{sd}\t{W}\t{b:.1f}\t{time.time()-s:.2f}\n')
