# look for a JPEG DC-refinement scan (fixed number of bytes per row of blocks) inside the long dense clips.
# For every window of 3072 bytes and every lag 20..400: correlation of byte values. usage: planes.py noise.pkl
import sys,pickle,numpy as np
d=pickle.load(open(sys.argv[1],'rb'));g=lambda k:[v for m,v in d.items() if m.startswith(k)][0]['a'][1600:].astype('f8').reshape(-1)
nt=0
for k in('425f50ca','a77b5c54','d66ea459','fa8ce465','8f9439bb','06c77a84','caf5ccfe','d7eb3980'):
    x=g(k);x=x[:np.nonzero(abs(x)>.02)[0][-1]];W=3072;R=[]
    for s in range(0,len(x)-W,W//2):
        v=x[s:s+W];v=np.sign(v-np.median(v));v=v-v.mean();F=np.fft.rfft(v,2*W);c=np.fft.irfft(abs(F)**2)[:401];c=c/c[0]*W/(W-np.arange(401));c=c[20:]
        i=int(c.argmax());nt+=381;R.append((c[i]*np.sqrt(W),i+20,s))
    R.sort(reverse=True);print(k,len(x),'windows',len(R),'best (z, lag, position):',[(round(float(a),1),b,c) for a,b,c in R[:9]])
print('comparisons',nt)
