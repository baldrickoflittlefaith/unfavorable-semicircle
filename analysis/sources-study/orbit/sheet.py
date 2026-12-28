"""Contact sheet of images. usage: sheet.py out.jpg columns width image..."""
import sys,cv2,numpy as np
c,w=int(sys.argv[2]),int(sys.argv[3]); o=[]
for p in sys.argv[4:]:
    a=cv2.imread(p); a=cv2.resize(a,(w,round(w*.5625))); cv2.putText(a,'_'.join(p.split('/')[-1].split('_')[1:])[:-4],(3,12),0,.35,(0,255,255),1); o.append(a)
while len(o)%c: o.append(np.zeros_like(o[0]))
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[i:i+c]) for i in range(0,len(o),c)]))
