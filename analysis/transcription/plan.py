import json,re,sys,urllib.parse as u
S,P=sys.argv[1:]
one="RELOCK|BRILL 49999|N_ BRILL|REDLOC|ZUFCHO|LONE|WINGSET|RETIO|LIMIT|SQEN|RESQEN|CREM|LOVE|JALVINSACH|MAX_TEND MALFORM|RECOVER|HARVEST|RAPID|CRIMP|FOLD|STEM|UPRIGHT|DIAGONAL|GOLDEN|HULL|LANYARD|BRING|HOLDOUT|RESET_STRANGE_YD"
rows=[];seen=set()
for f in json.load(open(S+"/ia2.json"))["files"]:
    n=f["name"]
    if f["source"]!="original": continue
    d,_,b=n.rpartition("/")
    if n=="youtube1.7z": out=S+"/dl/youtube1.7z"
    elif d=="youtube2" and re.match(r"♐? ?BRINE \d+-.*\.(webm|mp4)$",b): out=f"{P}/brine/{b}"
    elif d=="youtube2" and (m:=re.match(rf"♐? ?({one})(-.+)?\.(webm|mp4)$",b)): out=f"{P}/one-offs/second-channel/{b}"; seen.add((b[0]=="♐",m[1]) if m[1]=="BRILL 49999" else m[1])
    elif d=="stabilitory newing" and re.match(r"RATE\.",b): out=f"{P}/one-offs/stabilitory-newing/{b}"
    elif d=="other" and b.endswith((".webm",".mp4")): out=f"{P}/one-offs/ot-channel/{b}"
    else: continue
    rows.append((f["sha1"],int(f["size"]),out,"https://archive.org/download/unfavorablesemicircle_201912/"+u.quote(n)))
open(S+"/dl.sha1","w").write("".join(f"{r[0]}  {r[2]}\n" for r in rows))
open(S+"/dl.curl","w").write("".join(f'url = "{r[3]}"\noutput = "{r[2]}"\n' for r in rows))
print(len(rows),"files",round(sum(r[1] for r in rows)/1e6),"MB; second-channel titles:",len(seen))
