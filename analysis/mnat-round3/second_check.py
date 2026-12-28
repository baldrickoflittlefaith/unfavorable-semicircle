"""The second program's numbers against the transcripts of NIL, POINT, LEE, CAB.  Use: python3 second_check.py PROGRAM (no other file of this folder is used)"""
import subprocess,sys,csv
P="transcripts/"; AL="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"; R=lambda f:csv.DictReader(open(P+f,encoding="utf-8"))
out=lambda s,q,n:[int(x) for x in subprocess.run([sys.argv[1],str(s),str(q),str(n)],capture_output=True,text=True).stdout.split()]
print("Random(1).Next(2147483647):",out(1,2147483647,3),"(published: 534011718 237820880 1002897798)")
S={"NIL":dict(enumerate("".join(open(P+"nil.txt").read().split()))),"POINT":dict(enumerate("".join(open(P+"point.txt").read().split()))),"LEE":{int(r["number"]):r["transcript"] for r in R("twitter/lee.csv")}}
for n,s in (("NIL",205360484),("POINT",74861000),("LEE",260636531)):
    d={k:c for k,c in S[n].items() if c in AL}; x=out(s,36,max(d)+1); print(n,s,sum(AL[x[k]]==c for k,c in d.items()),"of",len(d))
t="ssequencesequences_"
for n,f,st in (("CAB","cab",223081250),("MUL","mul",306479546)):
    r=list(R(f"twitter/{f}-values.csv")); c={int(q["number"]):(q["letter"] or "_") for q in r}; x=out(st,19,4096 if n=="MUL" else 1024); print(n,st,"letter as in the list",sum(t[x[k]]==v for k,v in c.items()),"of",len(c),"; pairs of recording and number:",len({(q["sound"],x[int(q["number"])]) for q in r}),"for",len({q["sound"] for q in r}),"recordings; order:"," ".join(sorted({q["sound"] for q in r},key=lambda a:next(x[int(q["number"])] for q in r if q["sound"]==a))))
import os
f=[int(a) for a in open(os.path.join(os.path.dirname(__file__),"depth_files.txt")).read().split()]; x=out(27353390,101,len(f)); print("DEPTH 27353390",sum(a==b for a,b in zip(f,x) if a>=0),"of",sum(a>=0 for a in f),"; moved by one place",sum(a==b for a,b in zip(f,x[1:]) if a>=0))
G="0123456789ABCDEFGHIJKLMNOP?QRSTUVWXYZ"
for n,st in (("el",292334500),("ria",194592234)):
    r=list(R(f"twitter/{n}.csv")); x=out(st,37,6000); d=[(q["number"],q["transcript"],G[x[int(q["number"])]]) for q in r if G[x[int(q["number"])]]!=q["transcript"]]; print(n.upper(),st,len(r)-len(d),"of",len(r),"differ",d)
