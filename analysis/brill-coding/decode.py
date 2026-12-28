"""PY -B decode.py LIST.txt OUT.npz PART PARTS : mean of all frames (Y 50x50, U and V 25x25, in hundredths) and four sound measures of every file whose line number is PART modulo PARTS"""
import sys,subprocess,os,numpy as np
F=[f for f in open(sys.argv[1]).read().split('\n') if f]; p,P=int(sys.argv[3]),int(sys.argv[4]); I=np.arange(p,len(F),P); M=np.zeros((len(I),3750),np.uint16); S=np.full((len(I),5),np.nan,np.float32); t=sys.argv[2]+'.pcm'
def sound(x):   # length s, RMS dB, quietest 50 ms dB (whole blocks inside the first 5 s), first 10 ms over a tenth of the peak (s), peak
    r=44100; x=x.astype(np.float64)/32768; db=lambda e:10*np.log10(np.mean(e**2)+1e-12); y=x[:5*r]; n=r//20; b=y[:len(y)//n*n].reshape(-1,n); k=np.abs(y).max(); w=r//100; q=np.abs(y[:len(y)//w*w].reshape(-1,w)).max(1)
    return len(x)/r,db(y),min(db(z) for z in b),np.argmax(q>k/10)/100,k
for j,i in enumerate(I):
    v=subprocess.run(['ffmpeg','-v','error','-nostdin','-y','-threads','1','-i','file:'+F[i],'-map','0:v:0','-pix_fmt','yuv420p','-fps_mode','passthrough','-f','rawvideo','-','-map','0:a:0','-ac','1','-ar','44100','-f','s16le',t],capture_output=True).stdout
    a=np.frombuffer(v,np.uint8); a=a[:len(a)//3750*3750].reshape(-1,3750)
    if len(a): M[j]=np.round(a.mean(0)*100)
    x=np.fromfile(t,np.int16); 
    if len(x)>50000: S[j]=sound(x)
np.savez_compressed(sys.argv[2],i=I,m=M,s=S); os.remove(t)
