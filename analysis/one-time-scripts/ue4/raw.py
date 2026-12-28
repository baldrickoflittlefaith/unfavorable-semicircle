import sys,numpy as np
from PIL import Image
exec(open('dump.py').read().split("if __name__")[0])
out=Image.new('L',(48*8*3+40,270*4),60)
for i,(k,g) in enumerate((('caf5ccfe',1),('d7eb3980',3),('06c77a84',2))):
    a=get('inputs/noise.pkl',k)[1600:,0].astype('f8')*128
    b=a[:48*265].reshape(-1,48); lo=np.percentile(b,2)
    im=np.clip((b-lo)*g,0,255).astype('u1')
    out.paste(Image.fromarray(im).resize((384,265*4),0),(i*404,0))
    print(k,[ (r,round(b[r].mean(),1),round(b[r].std(),1)) for r in range(100,262,6)])
out.save(sys.argv[1])
