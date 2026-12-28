"""Pass H counted by the marks.  SPEED=work python3 -B all_hits_tally.py HITS.tsv"""
import sys,os,math; from collections import Counter,defaultdict; W=os.environ["SPEED"]+"/"; NM={l.split("\t")[0]:l.rstrip("\n").split("\t")[4].split("/")[-1][:24] for l in open(W+"list.tsv")}
R=[l.rstrip("\n").split("\t") for l in open(sys.argv[1])]; n=Counter(r[0] for r in R); H=defaultdict(dict); one=Counter()
for r in R:
    q,w,o=float(r[7]),float(r[9]),float(r[10])
    if w>=.5 and o<w/2 and abs(q-1)>.015: H[r[0],r[1],r[4]][round(float(r[3]),1),round(float(r[6]),1)]=(w,o,q,r[2],float(r[3]),r[5],float(r[6])); one[r[0]]+=1
print("pairs of starts laid by wave:",dict(n)," passing:",dict(one)); C={k:len(v) for k,v in H.items()}
for w in ("luck","other","same"):
    c=sorted([(v,k) for k,v in C.items() if k[0]==w],reverse=True); print("==",w,"pairs of soundtracks with a hit:",len(c)); 
    for v,k in c[:14 if w=="luck" else 60]:
        b=sorted(H[k].values(),reverse=True); print("%3d  %s -> %s   best %s"%(v,NM[k[1]],NM[k[2]],"; ".join("%.2f (%.2f) x%.4f=%.2f st %s%.2f>%s%.2f"%(x[0],x[1],x[2],12*math.log2(x[2]),*x[3:]) for x in b[:3])))
