"""The sections of the restored sound, measured. Borders were set by eye from maps of the sound. python -B sections.py > sections.txt"""
from lib import *
import sys
SEC=[(0,22.5,"T"),(22.5,28,"L"),(28,45,"Q"),(45,228,"N"),(228,252,"T"),(253,257,"L"),(257,277,"Q"),(277,373,"N"),(373,403,"Q"),(404,433,"L"),(433.5,530,"N"),(530,577,"T"),(578,582,"L"),(582,594,"T"),(594,637,"T"),(638,645,"Q"),(645,647,"L"),(648,662,"T"),(662,695,"T"),(695,815,"E"),(816,1000,"N"),(1000,1027,"Q"),(1027,1092,"T"),(1092,1136,"T"),(1137,1150,"T"),(1151,1187,"T"),(1189,1226,"T"),(1228,1250,"N")]
T=SR/2773.; m=1024
def side(h,a,b):
    n=int((b-a)*2773); s=h[int(a*SR):int(a*SR)+int(n*T)+3]; return np.stack([np.interp(np.arange(n)*T,np.arange(len(s)),s[:,c]) for c in (0,1)])
def measure(h,a,b):
    x=side(h,a,b); lev=20*np.log10(x.std(1)+1e-9); k=((x-x.mean(1,keepdims=True))**4).mean(1)/x.var(1)**2-3; out=[]
    for c in (0,1):
        r=0; q=0
        for s in range(0,x.shape[1]-m,m//2): F=np.fft.rfft(x[c,s:s+m]-x[c,s:s+m].mean(),2*m); a_=np.fft.irfft(abs(F)**2)[:65]; r=r+a_/(a_[0]+1e-12); q+=1
        r=r/q; i=int(r[3:].argmax())+3; out.append((i,r[i]))
    f=np.fft.rfft(x,2*x.shape[1]); c=np.fft.irfft(f[0]*np.conj(f[1])); lr=max(abs(c[:4]).max(),abs(c[-3:]).max())/np.sqrt((x[0]**2).sum()*(x[1]**2).sum()); return lev,k,out,lr
if __name__=="__main__":
    h=np.load(W+"/h.npy",mmap_mode="r"); print("T short rows, L left side only or nearly, N evenly noisy, Q quieter noise, E almost empty. Steps = seconds x 3,050 (very likely). Best row: distance of 3 to 64 steps with the highest likeness, mean of windows of 1,024 steps")
    print("from s\tto s\tkind\tsteps a side\tlevel L dB\tlevel R dB\tkurtosis L\tkurtosis R\tbest row L\tlikeness\tbest row R\tlikeness\tL with R")
    for a,b,k in SEC: l,q,o,lr=measure(h,a,b); print("%g\t%g\t%s\t%d\t%.0f\t%.0f\t%.2f\t%.2f\t%d\t%.2f\t%d\t%.2f\t%.2f"%(a,b,k,(b-a)*3050,l[0],l[1],q[0],q[1],o[0][0],o[0][1],o[1][0],o[1][1],lr))
