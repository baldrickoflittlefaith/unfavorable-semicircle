"""scan.py PART PARTS : the quick pass for every list of season 17 at all 26 widths: the first step of the program alone, one pass, without the hidden fifth. Writes scan-PART.tsv: list, width, bits, share left empty, seconds"""
from lists import *; import glob
k,n=int(A17[1]),int(A17[2]); torch.cuda.set_per_process_memory_fraction(3.*2**30/torch.cuda.get_device_properties(0).total_memory); net=getnet('analysis/straighten2/weights/net.pt'); have=set()
for f in glob.glob(H17+'/scan-[0-9]*.tsv'): have|={tuple(l.split('\t')[:2]) for l in open(f)}
for i,(nm,W) in enumerate([(nm,W) for nm in ALL for W in WS]):
    if i%n!=k or (nm,str(W)) in have: continue
    if i%n==k: x,_,c=make(nm)
    s=time.time(); b,r=bits(net,x,W,1,hid=folds(NX,c)==0); open(f'{H17}/scan-{k}.tsv','a').write(f'{nm}\t{W}\t{b:.1f}\t{r:.3f}\t{time.time()-s:.1f}\n')
