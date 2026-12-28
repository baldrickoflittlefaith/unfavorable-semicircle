"""Slips of the restored sound inside the sets. python3 -B slips.py FORM2.npy TMP   -> TMP/A.npy, A2.npy moved into line"""
import sys; from common import *; T=sys.argv[2]; EA=19719600//16*16
def best(a,b,m=2000): n=1<<20; c=np.fft.irfft(np.fft.rfft(a,n).conj()*np.fft.rfft(b,n))/len(a)/a.std()/b.std(); c=np.r_[c[-m:],c[:m+1]]; i=int(c.argmax()); return i-m,round(float(c[i]),3),round(float(c[m]),3)
for n,s,L,k,f in (("A large",EA-34*262144,262144,34,"A.npy"),("A half size",EA-34*262144-34*65536,65536,34,"A2.npy"),("B large",EB-46*131072,131072,46,0),("C large",EC-47*131072,131072,47,0),("D half size",ED-51*32768,32768,51,0)):
    Q=white(s,s+k*L).reshape(k,L); sh=[best(Q[i],Q[i+1]) for i in range(k-1)]; mv=[(i+1,)+v for i,v in enumerate(sh) if v[0]]; print(n,"pairs with a slide other than 0 (after picture, slide, likeness there, likeness at 0):",mv)
    if f:
        off=np.r_[0,np.cumsum([v[0] if v[1]>.1 else 0 for v in sh])]; off-=off[-1]; print("   place of each picture against the last:",off); np.save(T+"/"+f,np.array([white(s+i*L+int(o),s+(i+1)*L+int(o)) for i,o in enumerate(off)],"f4"))
