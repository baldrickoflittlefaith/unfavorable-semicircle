"""One copy of each soundtrack at 8,000 points a second, half precision, channels in turn.  LOOPS=workfolder python -B prep.py LIST      -> w/ID.f16, ch.tsv (ID, seconds, channels, largest difference between them)"""
import os,sys,subprocess,numpy as np; W=os.environ["LOOPS"]+"/"; P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/"; os.makedirs(W+"w",exist_ok=True); done={l.split("\t")[0] for l in open(W+"ch.tsv")} if os.path.exists(W+"ch.tsv") else set()
for l in open(sys.argv[1]):
    r=l.rstrip("\n").split("\t"); ch=min(2,int(r[2]))
    if r[0] in done: continue
    p=subprocess.Popen(["nice","ffmpeg","-nostdin","-v","error","-threads","1","-i",r[4] if r[4][0]=="/" else P+r[4],"-map","0:a:0","-ac",str(ch),"-ar","8000","-f","f32le","-"],stdout=subprocess.PIPE); n=0; d=0.
    with open(W+"w/%s.f16"%r[0],"wb") as o:
        while True:
            q=p.stdout.read(8000*60*4*ch); z=np.frombuffer(q[:len(q)//(4*ch)*4*ch],"f4")
            if not len(z): break
            n+=len(z)//ch
            if ch==2: d=max(d,float(np.abs(z[::2]-z[1::2]).max()))
            z.astype("f2").tofile(o)
    p.wait(); open(W+"ch.tsv","a").write("%s\t%.3f\t%d\t%.5f\n"%(r[0],n/8000,ch,d))
