"""kinds.py : the strict count, and what the values look like. Strict file = clock within 0.02 semitones of a step of one of the two ladders (44,100 lowered by quarter semitones, offset 0.01 or 0.135) and records of 8. Prints scores only."""
import pickle, re
from records import *
D = f"{W}/BE"; V = pickle.load(open(D+"/values.pkl", "rb")); G = pickle.load(open(D+"/groups.pkl", "rb")); known = []; nm = None
for l in open(f"{P}/analysis/belt-unreal/hits.txt"):
    m = re.match(r"⊕BELT (\d+)", l)
    if m: nm = "BE"+m[1]
    elif l.startswith("    ("): t = eval(l.strip()); known.append((nm, t[6], t[7]))
def lad(r): s = 12*np.log2(SR/r); return min(abs((s-o+.125) % .25-.125) for o in (.01, .135)) <= .02
def isk(v): return any(v[0] == k and v[2] < b and v[2]+v[3] > a for k, a, b in known)
E_ = [eighths(v[5])[0][2] < -6 for v in V]; L_ = [lad(v[4]) for v in V]; K_ = [isk(v) for v in V]; n = len(V); A = np.array([E_, L_, K_])
print(f"BELT: {n} sounds with a clock; on a ladder {sum(L_)}; records of 8 {sum(E_)}; both {int((A[0] & A[1]).sum())}; both and outside the known list {int((A[0] & A[1] & ~A[2]).sum())}, in", {k: sum(1 for i in range(n) if E_[i] and L_[i] and not K_[i] and V[i][0] == k) for k in sorted({v[0] for v in V})})
print("lines of 8 among clocks on a ladder", f"{(A[0] & A[1]).sum()/A[1].sum():.0%}", "and off it", f"{(A[0] & ~A[1]).sum()/(~A[1]).sum():.0%}")
for h, m in enumerate(G):
    f = [i for i in m if E_[i] and L_[i]]
    if h > 28 and not (f and len(V[m[0]][5]) > 3000): continue
    i = max(m, key=lambda i: len(V[i][5])); v = V[i][5]; s = v-uniform_filter1d(v, 301); F = np.abs(rfft(s, 2*len(s)))**2; a = irfft(F)[:400]; a = a/a[0]; p = 3+int(np.argmax(a[3:400])); q = np.percentile(np.abs(v), 99); e = [np.std(v[j::4])/v.std() for j in range(4)]; z = np.abs(v-np.median(v)) < .03*q; run = max((len(t) for t in "".join("1" if b else "0" for b in z).split("0")), default=0)
    print(f"group {h}: {len(m)} sounds ({len(f)} strict files, {sum(K_[i] for i in m)} at the known list), {V[i][0]}{V[i][1]} {V[i][2]:.2f}, clock {V[i][4]:.0f} ({12*np.log2(SR/V[i][4]):.2f}), {len(v)} values; likeness to the neighbour {a[1]:.2f}, 2 on {a[2]:.2f}, 4 on {a[4]:.2f}; best row {p} ({a[p]:.2f}); spread of the 4 places {min(e):.2f} to {max(e):.2f}; at the middle {z.mean():.0%}, longest run {run}")
