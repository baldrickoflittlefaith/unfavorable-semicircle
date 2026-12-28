"""Clip against DELOCK by waves: 4 bands, whole and 8 pieces, both directions, sign only.   python -B step1.py TMP"""
import sys, numpy as np
from scipy.signal import butter, sosfiltfilt, resample_poly
T=sys.argv[1]; SR=11025; Z=np.load(T+"/clips.npz"); D0=np.load(T+"/D.npy"); PAD=3*SR
mk=lambda a,k:{"sum":a.mean(1),"left":a[:,0],"right":a[:,1],"diff":(a[:,0]-a[:,1])/2}[k].astype(float)
dn=lambda x:resample_poly(x,1,4); BANDS={"all":(60,5300),"60-400":(60,400),"400-1500":(400,1500),"1500-5300":(1500,5300)}
bp=lambda x,b:sosfiltfilt(butter(4,b,"band",fs=SR,output="sos"),x)
def ncc(D,a):
    n=len(a); N=1<<(len(D)+n).bit_length(); q=np.fft.irfft(np.fft.rfft(D,N)*np.conj(np.fft.rfft(a,N)),N)[:len(D)-n+1]; cs=np.r_[0,np.cumsum(D*D)]; e=np.sqrt(np.maximum(cs[n:]-cs[:-n],1e-7*n))*np.linalg.norm(a)
    return np.abs(q)/(e+1e-12)
odd="cd022736"; others=[h for h in Z if h!=odd]
for side in("sum","left","right","diff"):
  for bn,b in BANDS.items():
    for sg in(0,1):
      if sg and (side!="sum"): continue
      f=lambda x:np.sign(bp(dn(x),b)) if sg else bp(dn(x),b)
      D=np.pad(f(mk(D0,side)),PAD); C={h:f(mk(Z[h],side)) for h in Z}
      own=[];wrong=[];pw=[];ok=0; pcs=[]
      for h in others:
        r=ncc(D,C[h]); i=int(r.argmax()); t=(i-PAD)/SR; ok+=abs((t-3.8+.1)%5-.1)<.2; own.append(r[i]); r[max(0,i-SR//2):i+SR//2]=0; wrong.append(r.max())
        n=len(C[h])//8; k=0
        for j in range(8):
          q=ncc(D,C[h][j*n:(j+1)*n]); m=int(q.argmax()); k+=abs(m-j*n-i)<.02*SR; lo=max(0,i+j*n-SR//2); q[lo:i+j*n+SR//2]=0; pw.append(q.max())
        pcs.append(k)
      print("%s %s%s: known own place %.2f-%.2f, on grid %d/26, pieces right %s | wrong place, whole: median %.2f max %.2f; pieces: median %.2f max %.2f"%(side,bn," SIGN" if sg else "",min(own),max(own),ok,sorted(pcs),np.median(wrong),max(wrong),np.median(pw),max(pw)))
      for rev in(0,1):
        a=C[odd][::-1] if rev else C[odd]; r=ncc(D,a); i=int(r.argmax()); n=len(a)//8; out=[]
        for j in range(8): q=ncc(D,a[j*n:(j+1)*n]); m=int(q.argmax()); out.append("%.2f@%.2f"%(q[m],(m-j*n-PAD)/SR))
        print("   odd%s whole %.2f@%.2f pieces (start of clip they imply) %s"%(" backwards" if rev else "",r[i],(i-PAD)/SR," ".join(out)),flush=True)
