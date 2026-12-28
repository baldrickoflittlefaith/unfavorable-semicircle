import numpy as np,json,os
S="/tmp/work"; R=S+"/hunt/speech"; V="PROJECT_FOLDER/viewer/review/segments.json"
AL="ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
def resamp(a,sr0,sr1):
    m=int(np.ceil(len(a)/sr0)+1)*sr0; F=np.fft.rfft(a,m); n=m//sr0*sr1; G=np.zeros(n//2+1,complex); k=min(len(F),len(G)); G[:k]=F[:k]; return np.fft.irfft(G,n)[:int(len(a)*sr1/sr0)]*n/m
def bp(a,sr,lo,hi):
    F=np.fft.rfft(a); f=np.fft.rfftfreq(len(a),1/sr); F[(f<lo)|(f>hi)]=0; return np.fft.irfft(F,len(a))
def templates(sr,pad=(.03,.05)):
    x=bp(np.load(S+"/ph/x.npy"),16000,90,1700); return [resamp(x[int((s["start"]-pad[0])*16000):int((s["start"]+max(s["length"],.3)+pad[1])*16000)],16000,sr) for s in json.load(open(V))]
def smooth(P,k):
    c=np.concatenate([[0],np.cumsum(P)]); i=np.arange(len(P)); a=np.maximum(i-k,0); b=np.minimum(i+k+1,len(P)); return (c[b]-c[a])/(b-a)
class Chunk:
    """normalised correlation of FFT-ed templates against one block"""
    def __init__(s,a,N,sr,band,white,keep):
        f=np.fft.rfftfreq(N,1/sr); B=(f>band[0])&(f<band[1]); A=np.fft.rfft(a,N)
        s.W=B/np.sqrt(smooth(abs(A)**2,int(8*N/sr/2))+1e-7*(abs(A[B])**2).max()+1e-9) if white else B*1.0
        s.A=A*s.W; y=np.fft.irfft(s.A,N); s.cs=np.concatenate([[0],np.cumsum(y*y)]); s.N=N; s.L=keep; s.fl=s.cs[-1]/len(a)*1e-2+1e-12
    def ncc(s,F,n):
        G=F*s.W; q=np.fft.irfft(s.A*np.conj(G),s.N)[:s.L]; nt=np.sqrt((abs(G)**2).sum()*2/s.N); e=np.minimum(np.arange(s.L)+n,s.N)
        return np.abs(q)/(np.sqrt(np.maximum(s.cs[e]-s.cs[:s.L],0)+s.fl*n)*nt+1e-12)
