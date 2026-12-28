# Download originals of an archive.org item, resumable, SHA-1 checked. Skips files already held elsewhere in the project.
import json,sys,os,subprocess,hashlib,urllib.parse
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
S,P,item,n=sys.argv[1:]; P=Path(P); d=json.load(open(f"{S}/ia/meta/{item}.json")); out=P/"archive-org"/item; out.mkdir(parents=True,exist_ok=True)
fs=[x for x in d["files"] if x.get("source")=="original" and not x["name"].endswith(("_files.xml","_meta.sqlite","_meta.xml","__ia_thumb.jpg")) and x.get("sha1")]
def sha(p):
    h=hashlib.sha1()
    with open(p,"rb") as f:
        while b:=f.read(1<<22): h.update(b)
    return h.hexdigest()
size={}
for r in ("stabilitory-newing-BROTHER","stabilitory-newing-BELT","brine","one-offs"):
    for q in (P/r).rglob("*"):
        if q.is_file(): size.setdefault(q.stat().st_size,[]).append(q)
size.setdefault(297615773,[]).append(Path(S)/"dl/youtube1.7z")
have=[]
def get(x):
    name=x["name"]; t=out/name
    if out.resolve() not in t.resolve().parents: return ("BADNAME",name)
    n=int(x["size"])
    if t.exists() and t.stat().st_size==n and sha(t)==x["sha1"]: return ("ok",name)
    for q in size.get(n,[]):
        if sha(q)==x["sha1"]:
            if q.name=="youtube1.7z": t.parent.mkdir(parents=True,exist_ok=True); subprocess.run(["cp","-p",str(q),str(t)]); return ("ok",name)
            have.append(f"{name}\t{q.relative_to(P)}"); return ("held",name)
    t.parent.mkdir(parents=True,exist_ok=True); part=t.with_name(t.name+".part"); url=f"https://archive.org/download/{item}/{urllib.parse.quote(name)}"
    for k in range(6):
        subprocess.run(["curl","-sfL","--retry","4","--retry-delay","5","--speed-limit","2000","--speed-time","60","-C","-","-o",str(part),url])
        if part.exists() and part.stat().st_size>=n:
            if sha(part)==x["sha1"]: part.rename(t); return ("ok",name)
            part.unlink()
    return ("FAILED",name)
fs.sort(key=lambda x:int(x["size"])); c={}; done=0
with ThreadPoolExecutor(int(n)) as ex:
    for s,name in ex.map(get,fs):
        c[s]=c.get(s,0)+1; done+=1
        if s not in("ok","held"): print(s,name,flush=True)
        if done%100==0: print(done,len(fs),c,flush=True)
(out/"ALREADY-IN-PROJECT.tsv").write_text("\n".join(sorted(have))+"\n") if have else None
print("DONE",item,c,flush=True)
