"""Reads HARVEST once and keeps the 5,000 corner points a second (every 8.82 samples, from 2.47): python points5k.py VIDEO OUT.i16     175,000,000 points, 350 MB. Streams."""
import sys,subprocess,numpy as np
p=subprocess.Popen(["nice","ffmpeg","-nostdin","-v","error","-threads","1","-i",sys.argv[1],"-map","0:a:0","-ac","1","-f","s16le","-"],stdout=subprocess.PIPE)
B=441*20000; o=open(sys.argv[2],"wb"); tail=np.zeros(0,np.int16); a=0; PH=2.47   # B samples = 1,000,000 points
while True:
    q=p.stdout.read(2*(B+16-len(tail))); z=np.concatenate([tail,np.frombuffer(q,np.int16)]); n=min(1000000,int((len(z)-2-PH)/8.82)); 
    if n<=0: break
    s=np.arange(n)*8.82+PH; i=s.astype(np.int64); w=s-i; y=z.astype(np.float32); o.write(np.round(y[i]*(1-w)+y[i+1]*w).astype(np.int16).tobytes()); a+=n
    if n<1000000: break
    tail=z[B:].copy()
print(a)
