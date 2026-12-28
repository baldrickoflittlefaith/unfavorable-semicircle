"""H of CHECKS.txt.  gcc -O3 -march=native -ffast-math -shared -fPIC -o invert.so analysis/lock-right/invert.c -lm
  nice python3 -I -B analysis/lock-right/invert.py LOCK.f32 invert.so TRIES > analysis/lock-right/invert.txt"""
import sys, io, ctypes as C, numpy as np, soundfile as sf
from concurrent.futures import ThreadPoolExecutor
lib=C.CDLL(sys.argv[2]); ip=np.ctypeslib.ndpointer(C.c_int); lib.search.restype=C.c_double; lib.search.argtypes=[ip,np.ctypeslib.ndpointer(C.c_float),np.ctypeslib.ndpointer(C.c_float),C.c_int,C.c_long,C.c_double,C.c_double,C.c_uint64]
W=[6,6,5,5,4,4,3,3]+([7,2,2,6]+[3]*13)*4
def pack(p): s="1101"+"".join(format(int(v),f"0{w}b") for v,w in zip(p,W)); return int(s,2).to_bytes(33,"big")
def mine(p): s=np.zeros(160,np.int16); lib.decode(np.array(p,np.int32).ctypes.data_as(C.c_void_p),s.ctypes.data_as(C.c_void_p)); return s
g=np.random.default_rng(1); bad=0
for _ in range(500):
    p=[int(g.integers(0,1<<w)) for w in W]; bad+=not np.array_equal(sf.read(io.BytesIO(pack(p)),format="RAW",subtype="GSM610",samplerate=8000,channels=1,dtype="int16")[0],mine(p))
print("my decoder against libsndfile, 500 random frames from rest:",bad,"differ",flush=True)
B=11815.4; P=B/160; x=np.fromfile(sys.argv[1],"<f4").reshape(-1,2)[:,1].astype(float); c=np.concatenate([[0],np.cumsum(x)]); e=15*P+np.arange(int((len(x)-20*P)/P))*P; v=np.diff(np.interp(e,np.arange(len(c)),c))/P
K=70; k=np.arange(1,K+1); z=np.exp(2j*np.pi*k/160); H=(1-1/z)/(1-.9535/z)*np.sinc(k/160)      # the slow filter, and the averaging over one old sample
def job(a):
    name,r0,r1,back,seed,shift,n=a; m=v[r0*160:r1*160].reshape(-1,160).mean(0); F=np.fft.rfft(m)[1:K+1]/160; t=np.arange(160); q=(159-t if back else t)+shift
    M=np.exp(-2j*np.pi*np.outer(q,k)/160)*H/160; s=np.sqrt((abs(F)**2).sum()); T=np.concatenate([F.real,F.imag])/s; M=np.concatenate([M.real,M.imag],1)/s
    b=np.zeros(76,np.int32); return lib.search(b,np.ascontiguousarray(M,np.float32),T.astype(np.float32),2*K,n,.05,2e-5,seed),name,shift,b
n=int(float(sys.argv[3])); J=[]
for name,r0,r1,back in (("first frame, backwards",6110,6455,1),("same pattern, forwards",6110,6455,0),("control 5535, backwards",5530,5575,1),("control 3510, backwards",3510,4240,1)):
    for sh in np.arange(-1.5,.51,.25): J+=[(name,r0,r1,back,s,sh,n) for s in (1,2)]
with ThreadPoolExecutor(3) as ex: R=list(ex.map(job,J))
for name in dict.fromkeys(r[1] for r in R):
    q=sorted((r for r in R if r[1]==name),key=lambda r:r[0]); print(f"{name}: power left {q[0][0]:.4f} at shift {q[0][2]:+.1f}; next {[(round(r[0],4),float(r[2])) for r in q[1:6]]}"); print("   bytes",pack(q[0][3]).hex(" "))
