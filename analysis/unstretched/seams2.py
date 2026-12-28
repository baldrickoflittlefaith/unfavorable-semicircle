"""seams2.py WORK : the seam test of CHECKS.txt"""
import sys; import numpy as np; from scipy.fft import rfft,irfft; from scipy.signal import butter,sosfiltfilt
W=sys.argv[1]; S,OV,D=5160,352,1219.77; n=S-OV; X=[];Z=[]
for i in range(3): X.append(np.load(f'{W}/raw_form{i}.npz')['x']); z=np.load(f'{W}/path_form{i}.npz'); Z.append((int(z['p']),z['pos'],z['q']))
so=butter(3,[150,5000],'band',fs=44100,output='sos')
def piece(i,k): p=Z[i][0]; K=len(Z[i][1]); k=k if k>=0 else K+k; a=p+k*S; c=max(0,a-3000); return sosfiltfilt(so,X[i][c:a+S+3000].astype(float))[a-c+OV:a-c+S]
def dist(A,B):
    N=1<<14; d=np.arange(-600,4400); r=irfft(np.conj(rfft(B,N))*rfft(A,N),N)[d%N]; ca=np.r_[0,np.cumsum(A*A)]; cb=np.r_[0,np.cumsum(B*B)]; m=len(A); ea=ca[np.where(d>=0,m,m+d)]-ca[np.maximum(d,0)]; eb=np.where(d>=0,cb[np.where(d>=0,m-d,m)],cb[m]-cb[np.maximum(-d,0)]); r=r/np.sqrt(ea*eb+1e-9); r[m-np.abs(d)<700]=0; j=np.argsort(-r); f=[(int(d[j[0]]),round(float(r[j[0]]),3))]
    for q in j[1:]:
        if len(f)==4: break
        if all(abs(d[q]-u)>25 for u,_ in f): f.append((int(d[q]),round(float(r[q]),3)))
    return f
for i in (0,1):
    for e in (-1,-2):
        for b in (0,1):
            A,B=piece(i,e),piece(i+1,b)
            if len(A)<n or len(B)<n: continue
            steps=(-e-1)+b; qa=Z[i][2][e]; qb=Z[i+1][2][b]; print('FORM %d piece %d -> FORM %d piece %d: distance (match) %s | the rule gives %s'%(i,e,i+1,b,dist(A,B),', '.join('%.0f for %d step(s)'%((steps+g)*D+qb-qa,steps+g) for g in (1,2))))
