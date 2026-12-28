"""Sound at 8 kHz and 1 kHz from the 44.1 kHz mono file. python prep.py WORK   (reads WORK/h44.s16)"""
import sys,numpy as np; from scipy.signal import resample_poly,firwin,oaconvolve
W=sys.argv[1]; x=np.memmap(W+"/h44.s16",np.int16,"r"); B=44100*600; P=44100
def rs(R,out):
    f=open(out,"wb"); u,d=(80,441) if R==8000 else (10,441)
    for i in range(0,len(x),B):
        a=max(0,i-P); b=min(len(x),i+B+P); y=resample_poly(np.asarray(x[a:b],np.float32),u,d); s=(i-a)//441*(u*441//d); n=(min(len(x),i+B)-i)*u//d; f.write(y[s:s+n].astype(np.float32 if R<8000 else np.int16).tobytes())
rs(8000,W+"/h8.s16"); rs(1000,W+"/h1.f32")
