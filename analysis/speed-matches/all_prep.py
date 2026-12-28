"""Own copy of every soundtrack.  python -B all_prep.py LIST OUTDIR     LIST as analysis/side-difference/list.tsv. Under 20 minutes 8,000 points a second, longer ones 5,333; half precision; one side if both are equal within 0.002; silent ones left out.
ch.tsv: ID, seconds, sides, largest difference, points a second"""
import sys,os,subprocess,numpy as np
P=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+"/"; O=sys.argv[2]+"/"; done={l.split("\t")[0] for l in open(O+"ch.tsv")} if os.path.exists(O+"ch.tsv") else set(); tot=0
for l in open(sys.argv[1]):
    r=l.rstrip("\n").split("\t")
    if r[0] in done or r[4].startswith("ctl"): continue
    if any(m in r[4] for m in ("MOTH 10-","MOTH 47-","MOTH 55-")): print("left out, same sound as MOTH 0:",r[4].split("/")[-1]); continue
    f=r[4] if r[4][0]=="/" else P+r[4]; ch=min(2,int(r[2])); rate=5333 if float(r[1])>1200 else 8000
    p=subprocess.Popen(["nice","ffmpeg","-nostdin","-v","error","-threads","1","-i",f,"-map","0:a:0","-ac",str(ch),"-ar",str(rate),"-f","f32le","-"],stdout=subprocess.PIPE); n=0; d=0.; m=0.
    with open(O+"w/%s.f16"%r[0],"wb") as o:
        while True:
            q=p.stdout.read(rate*240*ch); z=np.frombuffer(q[:len(q)//(4*ch)*4*ch],"f4")
            if not len(z): break
            n+=len(z)//ch; m=max(m,float(np.abs(z).max())); 
            if ch==2: d=max(d,float(np.abs(z[::2]-z[1::2]).max()))
            z.astype("f2").tofile(o)
    p.wait(); fn=O+"w/%s.f16"%r[0]
    if m<1e-5: open(fn,"wb").close(); print("silent",f.split("/")[-1])
    elif ch==2 and d<=.002: x=np.fromfile(fn,"f2")[::2]; x.tofile(fn); ch=1
    tot+=os.path.getsize(fn); open(O+"ch.tsv","a").write("%s\t%.3f\t%d\t%.5f\t%d\n"%(r[0],n/rate,ch,d,rate))
print("%.2f GB"%(tot/1e9))
