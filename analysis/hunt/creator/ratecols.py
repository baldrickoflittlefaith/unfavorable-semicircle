import numpy as np
from PIL import Image
P='PROJECT_FOLDER/viewer/composites/columns/'
cols=[2,3]+list(range(7,14))+list(range(18,36)); ims=[]
for n in('rate','belt','brother'):
    a=np.fromfile(P+f'{n}.col',np.uint8).reshape(50,-1).astype(float); s=int(a.shape[1]**.5); a=a[:,:s*s]
    z=(a-a.mean(1,keepdims=True))/(a.std(1,keepdims=True)+1e-9); 
    for c in (cols[1:],[2]):
        m=z[c].mean(0).reshape(s,s); lo,hi=np.percentile(m,[2,98]); ims.append(Image.fromarray((np.clip((m-lo)/(hi-lo+1e-9),0,1)*255).astype(np.uint8)).resize((480,480),0))
W=Image.new('L',(1450,970))
for i,m in enumerate(ims): W.paste(m,((i//2)*483,(i%2)*485))
W.save('/tmp/work/hunt/creator/sn_avg.png')
