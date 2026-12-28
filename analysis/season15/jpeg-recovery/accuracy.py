# item 1: how well single byte values are known, from the refinement scan with its decoded bits, and in the DC scan
from t3 import *
for k,f in(('caf5ccfe','t3.npz'),('b99377a0','t3.npz'),('d7eb3980','t5.npz')):
    kk={'b99377a0':'caf5ccfe'}.get(k,k);L=np.load(f)['L'];x=clip(k);E,R=LAY[kk];V=TAB[k]-TAB[k][0];y=(x-TAB[k][0])[R:R+6144];n=6120
    P=np.zeros((128,128,3),int);P[:,:,0]=L&1;b=np.packbits(P.astype('u1').ravel());h=fitfir(V[b][:n],y[:n],16);f_=np.convolve(V[b],h,'same');res=(y-f_)[20:4900];sig=f_[20:4900]
    F=np.abs(np.fft.rfft(h,4096));fr=np.fft.rfftfreq(4096,1/44100);cut=fr[np.nonzero(F>F[:200].mean()*.7)[0][-1]]
    m=len(res)//512;PR=(abs(np.fft.rfft(res[:m*512].reshape(m,512)*np.hanning(512)))**2).mean(0);PS=(abs(np.fft.rfft(sig[:m*512].reshape(m,512)*np.hanning(512)))**2).mean(0);fq=np.fft.rfftfreq(512,1/44100);keep=fq<cut
    cap=np.log2(1+PS[keep]/PR[keep]).sum()/len(fq)
    print(k,'kept up to %.1f kHz of 22.05 (%.0f%% of the band lost)'%(cut/1e3,100*(1-cut/22050)),'error rms %.4f = 1/%.0f of full scale; signal rms %.3f; ratio %.1f dB; about %.2f bits known a byte at most here'%(res.std(),2/res.std(),sig.std(),20*np.log10(sig.std()/res.std()),cap))
a,b=clip('caf5ccfe'),clip('b99377a0');print('caf5ccfe and b99377a0: rms difference in the refinement scan %.4f'%(a-b)[6162:12280].std())
r=[]
for x in(a,b,(a+b)/2):
    L=np.load('t3.npz')['L'];P=np.zeros((128,128,3),int);P[:,:,0]=L&1;v=U8[np.packbits(P.astype('u1').ravel())]+1;y=(x+1)[6162:6162+6144];h=fitfir(v[:6100],y[:6100],16);r.append((y-np.convolve(v,h,'same'))[20:4900])
print('errors: first %.4f second %.4f average of both %.4f; correlation of their errors %.3f'%(r[0].std(),r[1].std(),r[2].std(),np.corrcoef(r[0],r[1])[0,1]))
