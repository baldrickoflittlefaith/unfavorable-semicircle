"""classify.py RESULT.jsonl [NAME_PART ...]: K1 and the rivals 'coder' and 'glide' for the 12 strongest runs with different T of each listed soundtrack."""
import sys, json, numpy as np, judge
from confirm import load, level, rows, limits
def width(q, lo, hi, up):
    """rows that the change takes from 20 to 80% of the way; q runs from outside to inside"""
    m = (lo+hi)/2; k = np.flatnonzero(q >= m)
    if not len(k): return 99
    k = k[0]; a = k
    while a > 0 and q[a-1] > lo+.2*(hi-lo): a -= 1
    b = k
    while b < len(q)-1 and q[b] < lo+.8*(hi-lo): b += 1
    return b-a+1
for l in open(sys.argv[1]):
    d = json.loads(l); nm = d["f"].split("/")[-1]
    if sys.argv[2:] and not any(p in nm for p in sys.argv[2:]): continue
    r = judge.runs(d["R"]); 
    if not r: continue
    pick = []
    for g in r:
        if all(abs(g["T"]/h["T"]-1) > .004 for h in pick): pick.append(g)
        if len(pick) == 12: break
    print(f"\n{nm[:44]} | {d['sec']:.0f} s | {len(r)} runs")
    for g in pick:
        T = g["T"]/1000; ch = {"both": "L", "L-R": "D"}.get(g["ch"], g["ch"]); a, b = g["a"], min(g["b"], g["a"]+400*T); full = b == g["b"]; pad = 30*T; x = load(d["f"], ch, a-pad, b+pad); t0 = max(0, a-pad); top = {"S": 18000, "A": 18000, "B": 18000, "C": 5000, "D": 5000}.get(g["lv"], 1200); y = level(x, 1.5/T, top); n = int(min(400, max(24, T*top*2.2)))
        try: i, q = limits(y, T, n, a, b, t0)
        except Exception as e: print("   ", "%.4f" % g["T"], "not measured"); continue
        ins = (i >= a) & (i+T <= b); hi = np.median(q[ins]) if ins.any() else 0; pre, post = q[i+T < a+.02], q[i > b]; lo1 = np.median(pre[:15]) if len(pre) > 4 else None; lo2 = np.median(post[-15:]) if len(post) > 4 else None
        half = len(q)//2; w1 = width(q[:half], lo1, hi, 1) if lo1 is not None else None; w2 = width(q[::-1][:half], lo2, hi, 1) if lo2 is not None and full else None
        M = rows(y, T, n); M = M[(i >= a) & (i+T <= b)]; P = np.abs(np.fft.rfft(M.mean(0)))**2; P[0] = 0; ov = P.sum()**2/(P**2).sum() if P.sum() else 0
        cod = [f"{s//100}:{T*s/128:.0f}x128" for s in (44100, 48000) if abs(T*s-128*round(T*s/128)) < .1 and round(T*s/128) > 0]
        ok = hi >= .5 and all(v is not None and v <= hi/2 for v in (lo1, lo2)) and w1 is not None and w1 <= 3 and w2 is not None and w2 <= 3
        s = lambda v, f="%.2f": "-" if v is None else f % v
        print(f"    {g['ch']:4s}{g['lv']} T {g['T']:.4f} ms ({g['T']*44.1:.2f}) {a:.2f}-{g['b']:.2f} s, inside {hi:.2f} before {s(lo1)} after {s(lo2)}, change {s(w1, '%d')} and {s(w2, '%d')} rows, overtones {ov:.1f}, Z {g['best']['Z']:.0f} H {g['best']['H']:.0f}", "| coder "+" ".join(cod) if cod else "", "| rhythm or loop" if T > .25 and not ok else "", "| under 3 overtones" if ov < 3 else "", "| K1 PASS" if ok else "")
