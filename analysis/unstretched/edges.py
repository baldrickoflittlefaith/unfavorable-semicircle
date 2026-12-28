"""edges.py WORK : FORM 1's first seconds come back later in FORM 1. Exact shift, and where each shared stretch starts and stops, in blocks of 0.05 s under 2,000 Hz (runs of 0.2 s)."""
import sys; import numpy as np; from scipy.signal import resample_poly,butter,sosfiltfilt; from scipy.fft import rfft,irfft,next_fast_len
W=sys.argv[1]; SR=44100; so=butter(6,2000,fs=SR,output='sos'); A,B,C=[sosfiltfilt(so,np.load(f'{W}/form{i}.npy')[0].astype(float)) for i in range(3)]
def fine(q,h,lo): N=next_fast_len(len(h)); r=irfft(np.conj(rfft(q,N))*rfft(h,N),N)[:len(h)-len(q)+1]; e=np.r_[0,np.cumsum(h*h)]; r=r/np.sqrt((e[len(q):]-e[:-len(q)])*(q@q)+1e-9); i=int(r.argmax()); return round(float(r[i]),3),lo+i
s1=[]
for t in range(0,35,2): lo=int((t+686.6)*SR); v,i=fine(B[t*SR:(t+2)*SR],B[lo:lo+int(2.4*SR)],lo); s1.append((t,v,i-t*SR))
print('FORM 1 against itself later: (second, score, shift in samples)',s1); m1=int(np.median([x[2] for x in s1])); print('middle shift',m1,'= %.4f s'%(m1/SR))
def run(X,Y,sh,t0,t1,lab):
    b=2205; w=8820; o=[]
    for t in np.arange(int(t0*SR),int(t1*SR),b):
        x=X[t:t+w]
        if t+sh<0 or t+sh+w>len(Y) or len(x)<w: o.append((t/SR,np.nan)); continue
        r=max((x@Y[t+sh+d:t+sh+d+w])/np.sqrt((x@x)*(Y[t+sh+d:t+sh+d+w]@Y[t+sh+d:t+sh+d+w])+1e-9) for d in range(-6,7,2) if 0<=t+sh+d<=len(Y)-w); o.append((t/SR,r))
    print(lab,' '.join('%.2f:%.2f'%q for q in o))
run(B,B,m1,34.5,37.2,'FORM 1 start repeats until:'); run(B,A,9275495,34.5,37.2,'FORM 0 stretch begins at (FORM 1 time):'); run(B,A,9275495,685.8,686.9,'FORM 0 stretch near its end (FORM 1 time):'); run(B,B,-m1,685.8,688,'the repeat near its start (FORM 1 time):')
