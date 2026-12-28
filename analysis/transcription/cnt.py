import re,html,glob
num=r"(\d[\d,]*|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|sixteen|twenty|thirty|fifty|hundred|thousand)"
for f in sorted(glob.glob("wk/*.html")):
    s=re.sub(r"(?s)<(script|style).*?</\1>","",open(f,errors="replace").read())
    t=re.sub(r"\s+"," ",html.unescape(re.sub(r"<[^>]+>"," ",s))).split("Unfavorable-Semicircle-Wiki")[-1]
    print("\n###",f[3:-5],len(t),"|",t[:330])
    seen=0
    for x in re.split(r"(?<=[.!?:]) ",t[330:]):
        if re.search(num+r"[^.]{0,40}\b(videos|parts|entries|tweets|posts)\b|\b(series|posting)\b[^.]{0,40}\b(end|ended|consist|contain|complete|stopp)|last (video|one)|numbered|skipped|missing|not uploaded",x,re.I):
            print("  -",x[:330]); seen+=1
            if seen>9: break
