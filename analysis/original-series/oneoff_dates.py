# Upload time, length and description of the first channel's one-off videos, from the community's old database as saved by the Internet Archive.
# Run from the project folder: python3 -I analysis/original-series/oneoff_dates.py > analysis/original-series/oneoff_dates.txt
import re,html
from pathlib import Path
W=Path("sources/web-finds/unfavorablesemicircle.com")
text=lambda s:re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",s))).strip()
seen=set()
for f in sorted(W.glob("*.html")):
    p=f.read_text(errors="replace")
    if "_video_" in f.name:
        t=text(re.sub(r"<(script|style).*?</\1>"," ",p,flags=re.S)); i=f.name.split("_video_")[1][:-5]
        if i in seen: continue
        seen.add(i); print("VIDEO",f.name[:14],i,"|",t[:420])
    else:
        for row in re.findall(r"<tr.*?</tr>",p,re.S):
            c=[text(x) for x in re.findall(r"<t[dh].*?</t[dh]>",row,re.S)]
            k=" | ".join(c)
            if len(c)>4 and not re.search(r"BRILL \d|♐ ?\d",k) and k not in seen: seen.add(k); print("ROW",f.name[:14],k[:260])
