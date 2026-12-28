"""run17w.py K N : worker K of N. Season 17 in the free-width test, programs unchanged; see CHECKS.txt. Begun again, it goes on. From the project folder. S2_TMP: scratch folder with pics/"""
import sys; A6=sys.argv[:]; sys.argv=[A6[0]]; sys.path.insert(0,'analysis/free-width')
from free import *
import glob; K,M=int(A6[1]),int(A6[2]); H6='analysis/free-width/season-17'; LOST['17']=LOSS['17']; S='17'; x=part(colours(S),N); net=getnet('analysis/straighten2/weights/net.pt')
J=[(S,x,100,k,s,1 if k=='true' else 100+s,0) for k,s in [('true',0)]+mixed(KIND)]
J+=[(S,x,W,k,s,1 if k=='true' else 100+s,0) for W in WS[1:] for k,s in [('true',0)]+mixed(KIND)]
J+=[(f'{S}-{n}{k}',f,W,'true',k,1,0) for W in WS for k in range(1,5) for n,f in (('slow',slow),('known',known5))]
D_={}
for f in glob.glob(H6+'/runs*.tsv'): lib.TAB=f; D_.update(done())
lib.TAB=f'{H6}/runs-{K}.tsv'; done(); mem={}
for j,(case,y,W,kd,sd,c,f) in enumerate(J):
    if j%M!=K: continue
    if callable(y): mem[case]=y=mem[case] if case in mem else part(y(S,sd),N); sd=0
    one4(net,D_,case,y,100,W,kd,sd,c,f)
print('ended',time.strftime('%F'),flush=True)
