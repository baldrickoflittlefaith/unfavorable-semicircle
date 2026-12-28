"Which pictures pass the marks of A: from weave.txt (all kinds, printed with ALL=1). Same kind and same class in 2 tiles or more, or one known panel."
import re,sys,collections
pic=part=None; C=collections.defaultdict(list)
for l in open(sys.argv[1]):
    if l.startswith("=="): pic=l[3:].split(" shown")[0]
    elif "lone points" in l: part=l.split("|")[0].strip()
    elif " A1 class" in l:
        k=l[:17].strip(); m=re.search(r"A1 class +(\d+):.*?gain ([\d.-]+) \(chance to ([\d.]+)\).*A2 class +(\d+) stands out ([\d.-]+) \(chance to ([\d.]+)",l); c1,g1,m1,c2,g2,m2=[float(x) for x in m.groups()]
        if g1>m1 and g1>=.067: C[pic,k,"A1",int(c1)].append((part,g1))
        if g2>m2 and g2>=.015: C[pic,k,"A2",int(c2)].append((part,g2))
last=None
for (p,k,a,c),v in sorted(C.items(),key=lambda t:(t[0][0],-len(t[1]))):
    t=[x for x in v if x[0]!="whole"]
    if len(t)>=2 or (p.split()[0] in ("GOLDEN","HARVEST") and t): print("%-24s %-9s %s class %2d in %d parts:"%(p,k,a,c,len(t))," ".join("%s %.2f"%x for x in v))
