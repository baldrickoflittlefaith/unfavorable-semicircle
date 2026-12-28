"""lead_check.py BRINEFOLDER FILE... : the lead's own blind search, without the first program's code, filter or places.
Said beforehand: ten seconds of each stretch, taken as they are (one value for each 1/5,000 s, no learned filter), are laid on every place of every whole file. The likeness is computed over windows of equal length
with the slow changes taken out of both. In Shotcut's file the best place must be start + seconds x 5,000 of the agent's table (within 200 bytes) and stand far above the next best; in the other files,
and with the sound backwards, nothing may stand out. Playing rate 5,000 a second is taken from the older entry; four starting phases are tried."""
import sys,glob,subprocess,numpy as np
from scipy.signal import oaconvolve
from scipy.ndimage import uniform_filter1d
hp=lambda x:x-uniform_filter1d(x,41)
D={}
T=[(0,90,71,24512058),(4,10,0,5507293),(4,100,54,27384818),(9,50,0,15454094),(10,120,70,13270869),(12,50,0,6244053),(15,20,0,11410422)]
files=[(f.split("/")[-3]+"/"+f.split("/")[-1] if "/x/" in f else "/".join(f.split("/")[-2:]),hp(np.fromfile(f,"u1").astype("f4"))) for f in sys.argv[2:]]
norm=[]
for n,F in files: N=50000; c=np.r_[0,np.cumsum(F.astype("f8")**2)]; norm.append(np.sqrt(np.maximum(c[N:]-c[:-N],N*1.)))
for k,t,s0,place in T:
    f=sorted(glob.glob(f"{sys.argv[1]}/*BRINE {k}-*.mp4")+glob.glob(f"{sys.argv[1]}/*BRINE {k}.mp4"))[0]
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-t","11","-i",f,"-ac","2","-ar","40000","-f","f32le","-"],capture_output=True).stdout,"f4").reshape(-1,2); a=a[:,0]-.594*a[:,1]      # the known second recording taken away, as in the older entry
    for name,rev in (("",0),("  backwards",1)):
        for (n,F),Z in zip(files,norm):
            if rev and "WebKit" not in n: continue
            b=(0,)
            for ph in (0,2,4,6):
                x=np.convolve(a,np.ones(4)/4,"same")[ph::8][:50000]; x=hp(x[::-1] if rev else x)
                r=oaconvolve(F,x[::-1],"valid")/(Z*np.linalg.norm(x)); i=int(r.argmax()); v=r[i]
                if v>b[0]: q=r.copy(); q[max(0,i-300):i+300]=0; b=(v,i,q.max())
            e=place+(t-s0)*5000; print(f"BRINE {k} from {t} s{name} | {n:42} best {b[0]:.3f} at {b[1]:>10,} (table says {e:,}: {b[1]-e:+,}) next best {b[2]:.3f}",flush=True)
