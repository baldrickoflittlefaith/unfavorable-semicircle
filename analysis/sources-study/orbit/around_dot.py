"""Is the area round the dot burnt out (flat), as in real 'black sun' frames? Share of pixels tied at the commonest grey level +-2, and the spread,
in a ring 1.3 to 3 dot widths from the centre. usage: around_dot.py brill_clean.png framedir dots.tsv"""
import sys,cv2,numpy as np
def ring(g,x,y,a,b):
    Y,X=np.mgrid[:g.shape[0],:g.shape[1]]; r=np.hypot(X-x,Y-y); v=g[(r>=a)&(r<b)].astype(int); m=np.bincount(v).argmax(); return f'level {m}, tied {np.mean(abs(v-m)<=2):.2f}, sd {v.std():.1f}, n {len(v)}'
g=cv2.imread(sys.argv[1],0)
print('BRILL ring round dot ',ring(g,820,855,40,90)); print('BRILL inside the disc',ring(g,557,98,0,50))
for l in open(sys.argv[3]):
    f,x,y,s,n=l.rstrip().split('\t'); s=float(s); print(n,ring(cv2.imread(sys.argv[2]+'/'+f,0),float(x),float(y),1.3*s,3*s))
