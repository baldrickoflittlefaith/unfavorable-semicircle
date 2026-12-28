"""run4.py LIST... : the lists of CHECKS.txt (known, season:S, widths:S, spread:S), one run after the other; begun again, it goes on where it stopped. From the project folder, S2_TMP: scratch folder with pics/"""
from lib4 import *
KIND={'turned':20,'pieces':10,'moved':6}; WS=(76,84,92,100,108,116,124,132); net=getnet('analysis/straighten2/weights/net.pt'); D_=done(); BT=H4+'/widths.tsv'
def mixed(K): return [(k,s) for _,k,s in sorted(((s-.5)/n,k,s) for k,n in K.items() for s in range(1,n+1))]
for nm in A4[1:]:
    t=time.time(); w,_,S=nm.partition(':')
    if w=="known":
        for k in range(1,6):
            x=part(known('17',k)[0],N)
            for kd,sd in (('true',0),('turned',1),('turned',2)): one4(net,D_,f'k17-{k}',x,100,100,kd,sd,1 if kd=='true' else 100+sd,0)
    else:
        x=part(colours(S),N); W0=WIDTH[S]
        if w=='season':
            for kd,sd in [('true',0)]+mixed(KIND): one4(net,D_,S,x,W0,W0,kd,sd,1 if kd=='true' else 100+sd,0)
        if w=='spread':
            for f in range(1,5): one4(net,D_,S,x,W0,W0,'true',0,1,f)
        if w=='widths':
            for kd,sd in [('true',0)]+mixed({'turned':20}):
                c=1 if kd=='true' else 100+sd; y=make_copy(x,kd,sd,W0); hid=folds(N,c)==0; b={v:bits(net,y,v,1,hid=hid)[0] for v in WS}; m=max(b,key=b.get); open(BT,'a').write(f'{S}\t{kd}\t{sd}\t{m}\t'+' '.join(f'{v}:{q:.0f}' for v,q in b.items())+'\n'); one4(net,D_,S,x,W0,m,kd,sd,c,0)
    print(nm,'%.0f s'%(time.time()-t),time.strftime('%H:%M'),flush=True)
