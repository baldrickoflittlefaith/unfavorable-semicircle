"""python mix_table.py mix.tsv : for each kind of cover and level, how many of the 3 speeds (1/4, 1, 4) still give the right kind of message"""
import sys,ast,os,collections
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"reach_table.py")).read();RIGHT=ast.literal_eval(src[src.index("RIGHT=")+6:src.index("\nLEAD=")])
rows=[l.rstrip("\n").split("\t") for l in open(sys.argv[1])];col=list(dict.fromkeys(r[3] for r in rows));N=collections.defaultdict(lambda:[0,0]);wrong=collections.Counter()
for r in rows:
    K={v.rsplit(" ",1)[0] for v in r[4].split("; ") if v};ok=set(RIGHT[r[1]].split("|"));N[r[1],r[3]][0]+=bool(K&ok);N[r[1],r[3]][1]+=1
    for k in K-ok:wrong[r[1],k]+=1
print("Vorbis 128 kbit/s; speeds 1/4, 1 and 4 together; the number is how much louder the signal is than the cover, in dB\n"+" "*12+"".join(f"{c:>13s}" for c in col))
for n in dict.fromkeys(r[1] for r in rows):print(f"{n:12s}"+"".join(f"{'%d/%d'%tuple(N[n,c]):>13s}" for c in col))
print("all".ljust(12)+"".join(f"{'%d/%d'%tuple(sum(N[n,c][i] for n in {r[1] for r in rows}) for i in(0,1)):>13s}" for c in col));print("hits of a wrong kind:",dict(wrong),"in",len(rows),"runs")
