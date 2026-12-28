"""lead_check.py BRINEFOLDER FILE... : the lead's own blind search for BRINE's second library, by the method of analysis/brine-rows/lead_check.py.
Said beforehand: ten seconds of raw sound from seven stretches that analysis/brine-cef/cheap.py did not use are laid on every place of each whole file. In libcef.dll 3.2272.2029 the best place must lie within 200 bytes
of the place in line.txt and reach 0.8; in another build of the same version and with the sound backwards nothing may stand out at that place."""
import sys,glob,subprocess,numpy as np
from scipy.signal import oaconvolve
from scipy.ndimage import uniform_filter1d
hp=lambda x:x-uniform_filter1d(x,41)
D={}
T=[(1,60,192/5000,27080633),(2,150,192/5000,13737212),(7,20,192/5000,17535647),(9,140,564810/5000,49086580),(10,30,192/5000,23381415),(11,155,735465/5000,38969498),(13,120,470535/5000,7619038)]
files=[(f.split("/")[-3]+"/"+f.split("/")[-1] if "/x/" in f else "/".join(f.split("/")[-2:]),hp(np.fromfile(f,"u1").astype("f4"))) for f in sys.argv[2:]]
norm=[]
for n,F in files: N=50000; c=np.r_[0,np.cumsum(F.astype("f8")**2)]; norm.append(np.sqrt(np.maximum(c[N:]-c[:-N],N*1.)))
for k,t,s0,place in T:
    f=sorted(glob.glob(f"{sys.argv[1]}/*BRINE {k}-*.mp4")+glob.glob(f"{sys.argv[1]}/*BRINE {k}.mp4"))[0]
    a=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(t),"-t","11","-i",f,"-ac","2","-ar","40000","-f","f32le","-"],capture_output=True).stdout,"f4").reshape(-1,2); a=a[:,0]-.594*a[:,1]      # the known second recording taken away, as in the older entry
    for name,rev in (("",0),("  backwards",1)):
        for (n,F),Z in zip(files,norm):
            if rev and "2029" not in n and "blui" not in n: continue
            b=(0,)
            for ph in (0,2,4,6):
                x=np.convolve(a,np.ones(4)/4,"same")[ph::8][:50000]; x=hp(x[::-1] if rev else x)
                r=oaconvolve(F,x[::-1],"valid")/(Z*np.linalg.norm(x)); i=int(r.argmax()); v=r[i]
                if v>b[0]: q=r.copy(); q[max(0,i-300):i+300]=0; b=(v,i,q.max())
            e=place+round((t-s0)*5000); print(f"BRINE {k} from {t} s{name} | {n:42} best {b[0]:.3f} at {b[1]:>10,} (table says {e:,}: {b[1]-e:+,}) next best {b[2]:.3f}",flush=True)
