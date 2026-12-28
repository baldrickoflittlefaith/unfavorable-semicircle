"""readall.py STRANDS PUB OUT GROW1 GROW2 : step 2. Strands averaged from the solved sounds, their left-out errors, planted names, and the unknown strings read by words. Withheld strings are counted, not printed."""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/mnat-round5")
from words5 import *; from names import load, name; from read import LM, TX, decode as letters_decode
q2, NM, D = load(sys.argv[2]); res = [r for f in sys.argv[4:] for r in pickle.load(open(f, "rb"))]; S = {}
for n in sorted({r["strand"] for r in res}):
    P = []
    for r in res:
        if r["strand"] != n: continue
        g = int(np.argmin([s[1] for s in r["stat"]])); P.append((r["stat"][g][1], r, {r["off"] + u: (t, e) for _, u, t, e in r[str(g)]}))
    P.sort(key=lambda x: x[0]); P = [p for p in P if p[0] < 2 * P[0][0] + 1][:12]; Z = max(r["off"] + r["K"] for _, r, _ in P) + 2; num = np.zeros(Z); den = np.zeros(Z)
    for s, r, _ in P: a = r["off"]; num[a:a + r["K"]] += (r["x"] - 1) / s ** 2; den[a:a + r["K"]] += s ** -2
    E = {}
    for _, _, d in P:
        for a, (t, _) in d.items():
            c = [(1 / s ** 2, dd[a][1]) for s, _, dd in P if a in dd]; E[a] = (t, sum(w * e for w, e in c) / sum(w for w, _ in c))
    p = (P[0][1]["par"] + P[0][1]["off"]) % 2; er = [e for _, (t, e) in sorted(E.items())]; S[n] = dict(y=(num / np.where(den > 0, den, np.nan))[p::2], sg=float(np.sqrt(np.mean(np.concatenate(er) ** 2))), med=float(np.median(abs(np.concatenate(er)))), er=er, known={(a - p) // 2: t for a, (t, _) in E.items()}, n=len(P))
def strings(y, sg): o = y > max(9., 3 * sg); e = np.flatnonzero(np.diff(np.r_[False, o, False].astype(int))); return [(int(a), int(b)) for a, b in zip(e[::2], e[1::2])]
CL = lambda s: 0 if s < 2 else 1 if s < 2.7 else 2 if s < 3.5 else 3
if __name__ == "__main__":
    print("strands, playings used, error of names left out (median / RMS):", {n: (d["n"], round(d["med"], 2), round(d["sg"], 2)) for n, d in S.items() if d["sg"] < 6}); cand = [t for t, w in NAMES.items() if 8 <= len(t) <= 30 and len(w) == 1 and re.search(r"[A-Za-z]{3}", t)]
    for c in (0, 1, 2):
        ok = [n for n, d in S.items() if CL(d["sg"]) == c]; T = collections.Counter()
        if not ok: print("class", c, "empty"); continue
        for t in rng.permutation(cand)[:400]:
            d = S[int(rng.choice(ok))]; e = np.concatenate([d["er"][j] for j in rng.permutation(len(d["er"]))[:12]])[:len(t)]; i = next(iter(NAMES[t])); sk = {u for u in SPLIT.findall(t) if W1[u] <= {i}}
            if len(e) < len(t): continue
            v = verdict(np.array(list(t.encode())) + e, d["sg"], 20, sk); T["planted"] += 1; T["best row right"] += v[0] == t; T[v[3] or "none"] += 1; T[(v[3] or "none") + " right"] += v[0] == t; T["names with a word known only from their own package"] += bool(sk)
        print("PLANTED class", c, "strands", ok, dict(T), flush=True)
    pickle.dump(S, open(sys.argv[3], "wb"))
