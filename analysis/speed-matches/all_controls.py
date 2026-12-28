"""Our own controls: known sounds slowed, alone and under others at 1/2 and 1/4 of their loudness.  SPEED=work python -B all_controls.py   (adds to list.tsv, ch.tsv and ctl.tsv in the work folder)"""
from all_lib import *; import subprocess
P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/"; M=[l.rstrip("\n").split("\t") for l in open(W+"list.tsv") if "\tctl " not in l]; find=lambda s:[m for m in M if s in m[4]][0]
def snd(m,a,n,r): x=np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-ss",str(a),"-t",str(n),"-i",P+m[4],"-map","0:a:0","-af","pan=mono|c0=c0","-ar",str(r),"-f","f32le","-"],capture_output=True).stdout,"f4"); return torch.tensor(x.copy())
C=[("DELOCK-Ntb",5,150,2,"LOCUS 12-"),("RETIO",10,193,3.3,"CULLET"),("NODE",600,300,5,"GOLDEN-"),("COEF",0,64,8,"♐ROOT"),("♐RUN",3000,300,13,"N_ BRILL"),("LOYAL",0,300,20,"LOCUS 4-"),("LOVE-y7",0,300,3.3,"HOLDOUT"),("♐BROTHER 0-",0,300,5,"HARVEST-Zi"),("LOYAL",600,300,13,"FOND 0-")]
o=open(W+"list.tsv","a"); c=open(W+"ch.tsv","a"); t=open(W+"ctl.tsv","w")
for n,(s,a,d,q,h) in enumerate(C):
    m=find(s); g=find(h); x=snd(m,a,d,8000); r=8000 if len(x)/8000*q<1200 else 5333; x=x-x.mean(); X=torch.fft.rfft(x); N=int(len(x)/8000*q*r)//2*2; Y=torch.zeros(N//2+1,dtype=X.dtype); k=min(len(X),len(Y)); Y[:k]=X[:k]; y=torch.fft.irfft(Y,N)*(N/len(x)); y=y*(.1/y.square().mean().sqrt())
    z=snd(g,2000 if float(g[1])>8000 else 0,N/r+1,r); z=z.repeat(int(np.ceil(N/max(1,len(z)))))[:N]; assert z.abs().max()>1e-3,h; z=z-z.mean(); z=z*(.1/z.square().mean().sqrt())
    for nm,v in (("alone",y),("half",z+.5*y),("quarter",z+.25*y)):
        k="ctl%d%s"%(n,nm[0]); v.numpy().astype("f2").tofile(W+"w/%s.f16"%k); o.write("%s\t%.1f\t1\t0\tctl %s x%g %s in %s\n"%(k,N/r,s,q,nm,h)); c.write("%s\t%.3f\t1\t0\t%d\n"%(k,N/r,r)); t.write("%s\t%s\t%g\t%g\t%s\t%s\n"%(k,m[0],q,a,nm,g[0]))
    print(s,"%.0f s"%(N/r),"under",h,flush=True)
