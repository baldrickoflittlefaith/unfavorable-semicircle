"""Picks out of search.txt the lines whose fit beats the best slid fit by 0.3, and says which of them really need a turn (unturned at least 0.1 worse).
python3 -B analysis/turned-shapes/strong.py analysis/turned-shapes/search.txt > analysis/turned-shapes/strong.txt"""
import re,sys
v=None; out={}
for f in sys.argv[1:]:
    for l in open(f):
        m=re.match(r"^(\S+): \d+ ",l)
        if m: v=m[1]; continue
        m=re.match(r"\s+(TURNED|flat sheet TURNED|plain repeat|plain repeat, flat): from (\d+), (\d+) frames, lag (-?\d+)( backwards)?; distances ([\d.]+).*?turn ([\d.]+)( mirrored)?, scale ([\d.]+), held-out ([-\d.]+) \(slid ([-\d.]+), .*?unturned ([-\d.]+)\), miss ([\d.]+)",l)
        if m:
            h,s=float(m[10]),float(m[11])
            if h-s>=.3: out.setdefault(v,[]).append((m[1],m[2],m[3],m[4]+(m[5] or ""),"turn "+m[7]+(m[8] or ""),"held",h,"slid",s,"unturned",m[12],"miss",m[13],"<- NEEDS A TURN" if "TURNED" in m[1] and h-float(m[12])>=.1 else ""))
for k,x in out.items():
    print(k,len(x)); [print("   ",*y) for y in x[:4]]
