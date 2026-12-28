"""Share of planted series found, from order_trials_A_*.txt.  Marks as before the runs: deep search (marks_deep.txt) letters with loss
allowed 52, letters without loss 15, digits 19; first 2048 draws (clock_steps.c, EL order) letters 13, digits 15.
Columns: found deep, found first-2048, median deep count, for old (truth tau 1), new (tau 1), new (tau 2).
usage: order_summary.py order_trials_A_*.txt > order_summary.txt"""
import sys,collections,statistics as S
D=collections.defaultdict(list)
for f in sys.argv[1:]:
    for l in open(f):
        m,s,k,lo,t,v,seed,w,fst=l.split(); D[(m,s,int(k),float(lo),f"{v}{t}")].append((int(w),int(fst)))
def mark(m,k): return (52 if k<=4 else 15, 13) if m=='letters' else (19,15)
print("mode season step loss |  old,tau1: deep first med |  new,tau1: deep first med |  new,tau2: deep first med   (n per cell)")
for key in sorted({x[:4] for x in D},key=lambda x:(x[0],int(x[1]),x[2],x[3])):
    m,s,k,lo=key; md,mf=mark(m,k); out=[]
    for v in ('old1','new1','new2'):
        r=D.get(key+(v,),[])
        if not r: out.append(' '*23); continue
        out.append(f"{sum(w>=md for w,_ in r)}/{len(r)} {sum(f>=mf for _,f in r)}/{len(r)} {S.median(w for w,_ in r):6.0f}")
    print(f"{m:7} {s:>3} {k} {lo:.2f} | "+" | ".join(f"{o:>23}" for o in out))
