# MD5 of every video's undecoded audio stream, many files per ffmpeg process.
import subprocess,sys,re,time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
S=Path(sys.argv[1]); fs=sorted(p for p in (S/"x_all").rglob("*") if p.is_file() and p.suffix in(".mp4",".mkv",".m4a") and "OR_" not in p.name)
def run(b):
    c=["ffmpeg","-nostdin","-v","error"]
    for p in b: c+=["-i",str(p)]
    for i in range(len(b)): c+=["-map",f"{i}:a:0","-c","copy","-f","md5","-"]
    r=subprocess.run(c,capture_output=True,text=True); return r.returncode,re.findall("MD5=(\\w+)",r.stdout)
def batch(b):
    # outputs can finish in any order on stdout, so give each its own file
    import tempfile,os
    with tempfile.TemporaryDirectory(dir=S) as d:
        c=["ffmpeg","-nostdin","-v","error"]
        for p in b: c+=["-i",str(p)]
        for i in range(len(b)): c+=["-map",f"{i}:a:0","-c","copy","-f","md5",f"{d}/{i}"]
        r=subprocess.run(c,capture_output=True)
        if r.returncode==0: return [(p,Path(d,str(i)).read_text().strip()[4:]) for i,p in enumerate(b)]
    if len(b)==1: return [(b[0],"noaudio")]
    h=len(b)//2; return batch(b[:h])+batch(b[h:])
t=time.time(); B=[fs[i:i+40] for i in range(0,len(fs),40)]
with ThreadPoolExecutor(9) as ex, open(S/"fp.tsv","w") as f:
    for r in ex.map(batch,B): f.writelines(f"{p.stem[-11:] if not re.search('[.]f[0-9]+$',p.stem) else re.sub('[.]f[0-9]+$','',p.stem)[-11:]}\t{h}\t{p}\n" for p,h in r)
print(len(fs),"files",round(time.time()-t),"s")
