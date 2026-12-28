"""report.py OUTDIR : prints the outcome of CHECKS.txt from the saved results"""
import sys,json,math,numpy as np
O=sys.argv[1]; J=lambda n:json.load(open(f"{O}/{n}.json")); T=J("times"); R=J("control"); K=list(R); lit,fam=K[:20],K[20:]
v=np.genfromtxt("analysis/crem-end/voice.tsv",names=True,delimiter="\t"); t,db,pr=v["seconds"],v["dB_above_the_pause_level"],v["periodicity"]; k=(t>1.2)&(t<40.95)
E=float(np.median(T["other verse follows"])); print(f"1. ROOM\nend of line 12: {E:.2f} s with 40 other verses after it; {np.median([T['line 13 follows'][str(n)][6] for n in range(1,10)]):.2f} s with line 13; old alignment, nothing after it: 'wishes' begins {T['nothing follows']['line12'][-1]:.2f}")
e=[x for c in K for s in "AB" for x in [float(np.median(R[c]["end5 "+s]))]]; a,b=np.percentile(e,[5,95])
for s in "AB": q=[float(np.median(R[c]["end5 "+s])) for c in K]; print(f"error of this estimate, distortion {s}: middle {np.median(q):+.2f} s, 5 to 95% {np.percentile(q,5):+.2f} to {np.percentile(q,95):+.2f}")
lo,hi=E-b,E-a; L=lambda s,p=False:((db>6)&k&(t>s)&((pr>.5)|(not p))).sum()*.02
print(f"both together: 5 to 95% {a:+.2f} to {b:+.2f}, so line 12 ends between {lo:.2f} and {hi:.2f} s")
for n,s in (("earliest",lo),("estimate",E),("latest",hi)): print(f"  loud after the {n} end, {s:.2f} s: {L(s):.2f} s, periodic {L(s,True):.2f} s")
print("  =>", "NO ROOM" if L(lo)<.3 else "ROOM" if L(hi)>=.3 else "not settled")
print("\n2. ERROR RATES (passes)")
for n in("hit","other line","nothing after","no voice after"):
    for s in "AB": f=lambda C:f"{sum(R[c][f'{n} {s}']['ok'] for c in C)} of {len(C)}"; S=[R[c][f'{n} {s}']['S'] for c in K]; print(f"  {n:15s}{s}: little-known {f(lit)}, famous {f(fam)} | S middle {np.median(S):.1f}, 90th percentile {np.percentile(S,90):.1f}, highest {max(S):.1f} | S of 3 or more: {sum(x>=3 for x in S)} of {len(S)}")
d=[R[c][f"hit {s}"]["cut"]-R[c]["words_begun"] for c in K for s in "AB" if R[c][f"hit {s}"]["ok"]]; print("  hits that pass: best cut minus words begun:",sorted(d))
try:
    for n in("crem","tail"):
        C=J(n); print(f"\n{'2. LINE 13 ON CREM, 19.5 to 40.95 s, after lines 7 to 12' if n=='crem' else 'SECONDARY: 34.6 to 40.95 s, after line 12 alone'}")
        for l in("harvest","broad"):
            q=C[l]; print(f"  comparison {l}: S {q['S']:.1f} at cut {q['cut']} | gain per cut {q['per_cut']}\n     1,000 verses: middle {q['verse_mid']:.1f}, 99th percentile {q['verse_p99']:.1f}, best {q['verse_best']:.1f}, as good {q['verse_good']} | 17 other lines: best {q['named_best']:.1f}, as good {q['named_good']} | wrong orders of line 13 as good: {q['order_good']} of {q['n_order']} | {'PASS' if q['ok'] else 'no'}")
            print("     best other lines:",sorted(q["named"].items(),key=lambda x:-x[1])[:4],"\n     best verses:",q["best_verses"][:6])
        if n=="crem":
            S=C["harvest"]["S"]-math.log(9); print(f"\n3. lines 1 to 13 against 1 to 12: {S:+.1f} =>","1 to 13 fits better" if S>=3 else "worse" if S<=-3 else "undecided")
except FileNotFoundError as x: print("not yet run:",x.filename)
