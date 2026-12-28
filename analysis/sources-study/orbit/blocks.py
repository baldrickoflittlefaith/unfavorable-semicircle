"""Which block grid does the brightness of the shared BRILL picture follow: 16 px chroma blocks (then brightness should show
half-period steps) or 8 px blocks? Also measures the disc, the dot and the bottom edge.
usage: blocks.py brill_clean.png june_22_brill_composite.jpg"""
import sys,numpy as np,cv2
g=cv2.imread(sys.argv[1],0).astype(np.float32); im=cv2.imread(sys.argv[2]).astype(np.float32)
sat=im.max(2)-im.min(2)
def spec(sig,ps):
    n=np.arange(len(sig)); sig=sig-np.convolve(sig,np.ones(41)/41,'same'); sig[:20]=0; sig[-20:]=0
    return np.array([abs((sig*np.exp(-2j*np.pi*n/p)).sum())/np.sqrt((sig**2).sum()*len(sig)) for p in ps])
ps=np.arange(4,40,.02)
for name,a in (('grey steps',np.minimum(abs(np.diff(g,axis=1)),12)),('grey steps y',np.minimum(abs(np.diff(g,axis=0)),12).T),('colour lines x',np.minimum(sat,120)),('colour lines y',np.minimum(sat,120).T)):
    h=np.median(a.reshape(10,-1,a.shape[1]).mean(1),0) if a.shape[0]%10==0 else a.mean(0)
    s=spec(a.mean(0),ps); bg=np.median(s); q=np.percentile(s,99)
    print(f'{name:15s} median {bg:.3f} p99 {q:.3f}',*[f'P={p:.2f}:{s[abs(ps-p)<.06].max():.3f}' for p in (17.65,8.825,5.883,4.4125,35.3)],'top',[f'{ps[i]:.2f}:{s[i]:.3f}' for i in np.argsort(-s)[:8]])
# landmarks
for name,m in (('disc',g>=235),('dot',g<=60)):
    n,l,st,c=cv2.connectedComponentsWithStats(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7))))
    for i in np.argsort(-st[1:,4])[:6]+1: print(name,'centre',c[i].round(1),'box',st[i][:4],'area',st[i][4],'equiv diam %.1f'%(2*np.sqrt(st[i][4]/np.pi)))
