# length, stereo, spectrum per band and value spread of each season 15/26 noise clip. usage: formats.py noise.pkl
# A clip that was resampled from a low rate has a hole above half that rate; a clip with one file byte per sample is flat up to YouTube's cut near 16-17 kHz.
import sys,pickle,numpy as np
d=pickle.load(open(sys.argv[1],'rb'));ed=[0,1000,2000,2500,3000,4000,5500,8000,11000,14000,16000,17000,18000]
print('clip      seasons n_videos ch samples first last  L/R r  sd    mean  | dB per band from',ed)
for m,v in d.items():
    if not {15,26}&set(v['seasons']) or v['label']=='silence':continue
    a=v['a'];z=np.nonzero(abs(a).max(1)>.02)[0];s=a[z[0]:z[-1]+1].astype('f8');n=len(s)//2048
    P=(abs(np.fft.rfft(s[:n*2048,0].reshape(n,2048)*np.hanning(2048),axis=1))**2).mean(0);f=np.fft.rfftfreq(2048,1/44100);db=10*np.log10(P+1e-9)
    x=s.reshape(-1);x=x[:1<<19]-x[:1<<19].mean();c=np.fft.irfft(abs(np.fft.rfft(x,2*len(x)))**2)[:1700];c/=c[0];t=sorted((j for j in range(24,1699) if c[j]>c[j-1] and c[j]>c[j+1]),key=lambda j:-c[j])[:3]
    print(m[:8],v['seasons'],v['count'],a.shape[1],len(s),z[0],z[-1],'%.2f %.2f %+.2f |'%(np.corrcoef(s.T)[0,1] if a.shape[1]==2 else 1,s.std(),s.mean()),' '.join('%d'%db[(f>=p)&(f<q)].mean() for p,q in zip(ed,ed[1:])),'| repeats',' '.join('%d:%.2f'%(j,c[j]) for j in t))
