import json,re
from pathlib import Path
K={c["key"]:c for c in json.load(open("viewer/web/3d.json"))}
special={"original-series":"clips/original-series","brill":"clips/brill","3d-composites":None,"composite-gallery":None,"mul":"clips/mul","brill-49999":"one-offs/brill-49999-long"}
none=[];done=[]
for f in sorted(Path("wiki/pages").glob("*/*.md")):
    s=f.read_text(); m=re.search(r"^::image [^|\n]*3[dD].*$",s,re.M)
    if not m or "::cloud" in s: continue
    n=f.stem; k=special[n] if n in special else next((x for x in (f"one-offs/{n}",f"clips/{n}",f"series/{n}-0",f"series/{n}-1",f"one-offs/{n}-0") if x in K),None)
    if not k: none.append(n); continue
    f.write_text(s[:m.start()]+f"::cloud {k}\n\n"+s[m.start():]); done.append(n+"->"+k)
print("added",len(done),done); print("no data yet:",none); import collections; print(collections.Counter(c["group"] for c in K.values()))
