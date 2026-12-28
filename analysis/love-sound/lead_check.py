# independent check: does the opening of LOVE come back at 27.29 s and 68.22 s? note-band energies, plain correlation at every shift
import sys,subprocess,numpy as np
from scipy.signal import stft
x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",sys.argv[1],"-ac","1","-ar","11025","-f","f32le","-"],capture_output=True).stdout,"f4")
print("seconds",len(x)/11025)
f,t,Z=stft(x,11025,nperseg=4096,noverlap=4096-1024); P=np.log(np.abs(Z)+1e-5)
n=np.arange(45,85,.5); B=np.array([P[np.argmin(abs(f-440*2**((m-69)/12)))] for m in n])
B-=np.median(B,0); B-=B.mean(1,keepdims=True); hop=1024/11025
for L in (10,20,27):
    k=int(L/hop); r=[]
    for s in range(int(5/hop),B.shape[1]-k): r.append((np.corrcoef(B[:,:k].ravel(),B[:,s:s+k].ravel())[0,1],s*hop))
    a=np.array([q[0] for q in r]); top=[]
    for c,s in sorted(r,reverse=True):
        if all(abs(s-u[1])>1 for u in top): top.append((round(float(c),3),round(s,2),round(float((c-a.mean())/a.std()),1)))
        if len(top)==5: break
    print("opening",L,"s: best (match, seconds, sd above the rest)",top)
