import sys,re
for n in "AB":
    R=[l.rstrip("\n").split("\t") for l in open(sys.argv[1]+"/loud_%s.tsv"%n)]; nm={l.split("\t")[0]:l.rstrip("\n").split("\t")[4].split("/")[-1][:36] for l in open(sys.argv[1]+"/l20.tsv")}
    for low in ("mid","low"):
        f=sorted([(float(r[5]),nm[r[0]],r[1],r[3],r[6],r[7]) for r in R if r[2]==low and r[4]=="0"],reverse=True); b=sorted([(float(r[5]),nm[r[0]],r[3],r[6],r[7]) for r in R if r[2]==low and r[4]=="1"],reverse=True)
        print(n,low,"forwards",f[:12],"\n    backwards",b[:3])
