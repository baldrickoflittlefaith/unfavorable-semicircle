"""check18.py WORK : the check of BELT 18 with separate code, from the video sound itself: bytes 986,880 to 987,740 of Minimal_Default.umap, joined by straight lines at 9,268.5 a second, on every place of the whole left channel of five videos; control: the bytes reversed. Prints time and likeness of the four best places."""
import numpy as np,subprocess,sys
B=np.memmap(sys.argv[1]+'/c.bin','u1','r'); 
r=[l.split('\t') for l in open(sys.argv[1]+'/c.tsv') if 'stock/21bb796881d4' in l][0]; h=np.asarray(B[int(r[0])+986880:int(r[0])+987740]).astype('i1').astype(float)
for n in (6,18,1,20,22):
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'stabilitory-newing-BELT/⊕BELT {n}.mp4','-ac','2','-ar','44100','-f','f32le','-'],capture_output=True).stdout,'<f4').reshape(-1,2)[:,0].astype(float)
    out=[]
    for lab,g in (('fwd',h),('file reversed',h[::-1])):
        t=np.arange(0,len(g)-1,9268.5/44100); w=np.interp(t,np.arange(len(g)),g); w=w-w.mean(); L=len(w); N=1<<int(np.ceil(np.log2(len(x)+L))); c=np.fft.irfft(np.fft.rfft(x,N)*np.conj(np.fft.rfft(w,N)),N)[:len(x)-L]; s=np.r_[0,np.cumsum(x)]; q=np.r_[0,np.cumsum(x*x)]; v=np.sqrt(np.maximum(q[L:]-q[:-L]-(s[L:]-s[:-L])**2/L,1e-3))[:len(c)]*np.linalg.norm(w); c=c/v; o=[]
        for _ in range(4): i=int(c.argmax()); o.append((round(i/44100,2),round(float(c[i]),3))); c[max(0,i-2000):i+2000]=-1
        out.append((lab,o))
    print('BELT',n,out)
