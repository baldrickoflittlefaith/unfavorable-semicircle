# per distinct clip: true signal extent, level histogram peaks, stereo relation. usage: extents.py noise.pkl
import pickle,sys,numpy as np
d=pickle.load(open(sys.argv[1],'rb'))
for m,o in d.items():
    if 15 not in o['seasons']: continue
    a=o['a'];c=a.shape[1]
    st='mono' if c==1 or np.abs(a[:,0]-a[:,1]).max()<1e-4 else 'STEREO r=%.2f'%np.corrcoef(a.T)[0,1]
    e=np.abs(a).max(1)
    out=[]
    for t in(.003,.02,.08):
        z=np.nonzero(e>t)[0];out.append((int(z[0]),int(z[-1]),int(z[-1]-z[0]+1)))
    x=a[out[1][0]:out[1][1],0]
    h,ed=np.histogram(x,np.linspace(-1.05,1.05,421));t=np.argsort(-h)[:5]
    F=np.abs(np.fft.rfft(x[:len(x)//4096*4096].reshape(-1,4096)*np.hanning(4096),axis=1)).mean(0)
    bw=[int(20*np.log10(F[int(f/44100*4096)-8:int(f/44100*4096)+8].mean()/F.max()+1e-9)) for f in(2000,3900,5400,8000,11500,14000,15500,17000,19000,21000)]
    print(m[:8],st,'n',len(a),'extents(.003,.02,.08)',out,'\n    modes',[(round(float((ed[i]+ed[i+1])/2),3),round(float(h[i]/h.sum()),3)) for i in t],'min/max',x.min().round(3),x.max().round(3),'dB@2,3.9,5.4,8,11.5,14,15.5,17,19,21k',bw)
