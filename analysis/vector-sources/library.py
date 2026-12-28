"""Builds the library of outlines.  PYTHON -I library.py WORK SO SET...    Reads WORK/dl/SET/ (archives are read in place, nothing is unpacked or run); writes WORK/lib/SET.{ring,mask,tsv}"""
import sys, os; W,so=sys.argv[1:3]; os.environ["OUTLINE_SO"]=so; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from svg import *; import tarfile, gzip, json, subprocess, glob, io, time, re as _re
from scipy import ndimage as nd
N=128; BIG=400_000; DATE=dict(ocal018="2005-11",tango="2009-02",gnome="2014-03",gnomex="2014-03",adwaita="2016-09",breeze="2017-02",oxygen="2014-11",fa="2016-10",flags="2016-10",gameicons="2017-02",twemoji="2016-11",emojione="2016-12",noto="2017-05",oil="2010-11")
def drawings(n):
    for f in sorted(glob.glob(f"{W}/dl/{n}/*")):
        if f.endswith(".zst"):
            p=subprocess.Popen(["zstd","-dcq",f],stdout=subprocess.PIPE)
            for l in p.stdout:
                d=json.loads(l); yield str(d["page_url"]).replace("https://openclipart.org/",""),str(d["date_created"])[:10],(d.get("svg_content") or "").encode()
        else:
            t=tarfile.open(f,"r|*")
            for m in t:
                if m.isfile() and m.name.lower().endswith((".svg",".svgz")) and m.size<2*BIG:
                    b=t.extractfile(m).read()
                    if b[:2]==b"\x1f\x8b":
                        try: b=gzip.GzipFile(fileobj=io.BytesIO(b)).read(2*BIG)
                        except Exception: b=b""
                    yield m.name,DATE[n],b
def describe(ps):
    """(kind, mask) of the whole outline, the whole with holes filled, and up to 24 paths"""
    f=[p for p in ps if p[3]] or ps; b=bbox(f); M=mask(f,N,b); A=np.array([int(g.sum()) for g in M]); page=max(1,(np.ptp(np.array(b).reshape(2,2)[:,0])*np.ptp(np.array(b).reshape(2,2)[:,1]))*frame(b,N)[0]**2); keep=A<.93*page
    if keep.any() and not keep.all():      # a path that fills the page is a background: leave it out and frame again
        f=[p for p,k in zip(f,keep) if k]; b=bbox(f); M=mask(f,N,b); A=np.array([int(g.sum()) for g in M])
    w=np.zeros((N,N),np.uint8)
    for g in M: w|=g
    r=[("whole",-1,w)]; h=nd.binary_fill_holes(w).astype(np.uint8)
    if h.sum()>1.02*w.sum(): r.append(("whole-holes-filled",-1,h))
    c=nd.binary_fill_holes(np.pad(nd.binary_closing(np.pad(w,4),np.ones((3,3))),0)[4:-4,4:-4]).astype(np.uint8)
    if (c!=h).sum()>.01*w.sum(): r.append(("whole-closed",-1,c))
    if len(f)>1:
        for i in np.argsort(-A)[:24]:
            if A[i]<40 or A[i]>.98*w.sum(): continue
            r.append(("path",int(i),mask([f[i]],N,bbox([f[i]]))[0]))
    return r,f
if __name__=="__main__":
    os.makedirs(W+"/lib",exist_ok=True)
    for n in sys.argv[3:]:
        t=time.time(); seen=set(); R=open(f"{W}/lib/{n}.ring","wb"); G=open(f"{W}/lib/{n}.mask","wb"); T=open(f"{W}/lib/{n}.tsv","w"); c=dict(drawings=0,large=0,late=0,unreadable=0,empty=0,outlines=0,same=0)
        for name,date,b in drawings(n):
            c["drawings"]+=1
            if n!="noto" and date>="2017-03": c["late"]+=1; continue
            if len(b)>BIG: c["large"]+=1; continue
            try: ps=paths(b)
            except Exception: c["unreadable"]+=1; continue
            if not ps: c["empty"]+=1; continue
            try: r,_=describe(ps)
            except Exception: c["unreadable"]+=1; continue
            for k,i,g in r:
                o,A,x,y=rings(g)
                if A<40: continue
                q=np.packbits(o).tobytes()
                if q in seen: c["same"]+=1; continue
                seen.add(q); R.write(q); G.write(np.packbits(g).tobytes()); T.write("\t".join([n,_re.sub(r"\s+"," ",name),date,k,str(i),"%d"%A])+"\n"); c["outlines"]+=1
        print(n,c,"%.0fs"%(time.time()-t),flush=True)
