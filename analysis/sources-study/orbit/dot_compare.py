"""The BRILL dot beside real 'black sun' dots, each at the same dot size, as brightness ranks. usage: dot_compare.py brill_clean.png out.jpg framedir dots.tsv"""
import sys,cv2,numpy as np
def rk(a): v,i,n=np.unique(a.ravel(),return_inverse=True,return_counts=True); e=np.cumsum(n); return ((e/a.size)[i.ravel()]*255).reshape(a.shape).astype(np.uint8)
F=sys.argv[3]; L=[(sys.argv[1],820,855,30,'BRILL')]
for l in open(sys.argv[4]) if len(sys.argv)>4 else []: f,x,y,s,n=l.rstrip('\n').split('\t'); L.append((F+'/'+f,float(x),float(y),float(s),n))
o=[]
for p,x,y,s,n in L:
    for full in (1,0):
        g=cv2.imread(p,0); g=rk(cv2.GaussianBlur(g,(0,0),.7)); w=int(5*s); q=np.pad(g,w,mode='edge'); X,Y=int(x)+w,int(y)+w
        a=cv2.resize(cv2.imread(p) if full else cv2.cvtColor(q[Y-w:Y+w,X-w:X+w],8),(300,300)); cv2.putText(a,n+(' whole' if full else ' dot'),(4,14),0,.42,(0,200,255),1); o.append(a)
cv2.imwrite(sys.argv[2],np.vstack([np.hstack(o[i:i+4]+[o[0]*0]*(4-len(o[i:i+4]))) for i in range(0,len(o),4)]))
