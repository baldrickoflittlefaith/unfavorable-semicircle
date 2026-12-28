"""run.py LIST... : runs the lists named, in order, one run after the other on the graphics card; begun again, it goes on where it stopped. From the project folder, S2_TMP: scratch folder with pics/ (the public-domain pictures)"""
from lib import *
torch.cuda.set_per_process_memory_fraction(2.6*2**30/torch.cuda.get_device_properties(0).total_memory)
def lst(nm):
    a=nm.split(':'); w=a[0]; S=a[1]
    if w=='known': return [(f'k{S}-{k}',lambda S=S,k=k:known(S,k)[0],WIDTH[S],'true',0,0,f) for k in range(int(a[2])) for f in range(int(a[3]))]
    if w=='knowncopies': return [(f'k{S}-{k}',lambda S=S,k=k:known(S,k)[0],WIDTH[S],kd,sd,sd,f) for k in range(int(a[2])) for kd,sd in (('pieces',1),('pieces',2),('turned',1),('moved',1)) for f in range(int(a[3]))]
    if w=='true': return [(S,lambda:colours(S),int(a[4]) if len(a)>4 else WIDTH[S],'true',0,c,f) for c in range(1,1+int(a[2])) for f in range(int(a[3]))]
    if w=='copies':      # copies:SEASON:pieces,turned,moved,shuffled:folds , kinds mixed so that a stop leaves all kinds
        m=dict(zip(('pieces','turned','moved','shuffled'),map(int,a[2].split(',')))); q=sorted(((sd-.5)/N,kd,sd) for kd,N in m.items() for sd in range(1,N+1)); return [(S,lambda:colours(S),WIDTH[S],kd,sd,100+sd,f) for _,kd,sd in q for f in range(int(a[3]))]
net=getnet('analysis/straighten2/weights/net.pt'); D_=done()
for nm in sys.argv[1:]:
    t=time.time(); L=lst(nm); last=None
    for case,mk,W,kd,sd,c,f in L:
        if last!=case: x=mk(); last=case
        one(net,D_,case,x,W,kd,sd,c,f)
    print(nm,len(L),'runs, %.0f s'%(time.time()-t),time.strftime('%H:%M'),flush=True)
