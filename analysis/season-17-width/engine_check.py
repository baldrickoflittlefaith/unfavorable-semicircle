"""engine_check.py PART PARTS : stored runs of straighten4 (1,800 videos, 100 wide, layouts scored on the same hidden fifth) made again with the compiled model and the same seed, and with the frozen model and another seed. Writes S2_TMP/engine-PART.tsv: case, kind, seed, stored score, compiled, frozen with another seed, seconds of both"""
from lists import *; import csv,engine,fast,place
fast.install(); k,n=int(A17[1]),int(A17[2]); torch.cuda.set_per_process_memory_fraction(3.*2**30/torch.cuda.get_device_properties(0).total_memory); f='analysis/straighten2/weights/net.pt'; old=getnet(f); new=getnet(f); lo=place.logp; engine.install(new); ln=place.logp
S4={(r['case'],r['kind'],int(r['seed']),int(r['choice'])):float(r['score']) for r in csv.DictReader(open('analysis/straighten4/runs.tsv'),delimiter='\t') if r['fold']=='0' and r['width']=='100' and r['case'] in ('5','7b','16')}
L=[(S,kd,s,1 if kd=='true' else 100+s) for s in range(1,5) for S in ('5','7b','16') for kd in ('turned','pieces')]; L=[(S,'true',0,1) for S in ('5','7b','16')]+L; L=L[k::n]
for S,kd,sd,c in L:
    x=make_copy(part(colours(S),N),kd,sd,100); hid=folds(N,c)==0; o=[]; T=[]
    for net,lp,sh in ((new,ln,0),(old,lo,5)):
        place.logp=lp; torch.cuda.synchronize(); s=time.time(); p,_,_=everything(net,x,100,hid=hid,seed=10*c+1+sh); i,u,v=pairs(x,p,100,hid); o.append(1-u.sum()/v.sum()); T.append(time.time()-s)
    open(T2+f'/engine-{k}.tsv','a').write(f'{S}\t{kd}\t{sd}\t{S4[S,kd,sd,c]:.4f}\t{o[0]:.4f}\t{o[1]:.4f}\t{T[0]:.0f}\t{T[1]:.0f}\n')
