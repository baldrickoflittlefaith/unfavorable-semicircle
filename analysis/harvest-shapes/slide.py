"""The calculated shape slid over the whole middle.   python slide.py > slide.txt     Run like shapes_low.py, after it."""
from shapes_low import *; from scipy.signal import fftconvolve
q=np.load("plow.npy"); p,sg=q[:4],q[4]; i=rows(0); m=bright(i).astype(float); A,B=12240,22020
y=np.zeros((B-A)*625)
for t in range(A,B,60): w=np.array(P5[t*5000:t*5000+300000],float).reshape(-1,8); y[(t-A)*625:(t-A)*625+37500]=np.clip(((w/128+128-5.5)/.96)[:,3:6].mean(1),0,255)
f=lambda a,b: fftconvolve(a,b[::-1],"valid"); n=m.sum(); s1=f(y,m); s2=f(y*y,m); sd=np.sqrt(np.maximum(s2-s1*s1/n,1))
def slid(k): c=calc(i,k,p,sg)[:,3:6].mean(1); c=(c-c[m>0].mean())*m; return f(y,c)/np.sqrt((c*c).sum())/sd
a,b=slid(0),slid(7); lim=.3; h=(5*3600-A)*625; print("highest before 5:00: %.3f, moved picture %.3f; after 5:00: %.3f, moved picture %.3f; limit 0.3 (see CHECKS.txt)"%(a[:h].max(),b[:h].max(),a[h:].max(),b[h:].max())); pk=[]; z=a.copy()
while z.max()>lim: j=int(z.argmax()); pk.append((j,z[j])); z[max(0,j-11025):j+11025]=-1
pk.sort(); home=(N0+i[0]-A*625)%44100; e=[x for x in pk if x[0]/625+A<5*3600]
print("places over it: %d, of which before 5:00: %d"%(len(pk),len(e)))
for j,v in pk: s=int(j/625+A); print("%d:%02d:%02d %.2f at %+d frames"%(s//3600,s//60%60,s%60,v,(j-home+22050)%44100-22050),end=" | ")
print()
