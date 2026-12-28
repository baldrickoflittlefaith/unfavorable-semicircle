"""How many planted words are found at a limit.  judge.py LIMIT_REST LIMIT_FEW PLANTED.jsonl...   (FEW: LOCUS and ROOT)
Found: two neighboring steps of speed both reach the limit in windows that contain the word, with two of its own characters at their places in one of them."""
import json, sys
from search import mark

rest, few = float(sys.argv[1]), float(sys.argv[2]); P = [json.loads(l) for f in sys.argv[3:] for l in open(f)]; tab = {}
for p in P:
    best = {}
    for k, a, raw, own, other in p["got"]:
        h, got = mark(raw, other[1]) if own[1] >= .2 else (0., []); right = len({c for _, _, c in got[:3]} & set(p["word"][:p["put"]]))
        if right >= 2: best[k] = max(best.get(k, 0.), h)
    s = max([min(best[k], best.get(k + 1, 0.)) for k in best] + [0.]); limit = few if p["file"].split("/")[-1].startswith(("♐LOCUS ", "♐ROOT")) else rest; p["found"] = s >= limit
    tab.setdefault(p["level"], []).append((s, p))
for db, t in sorted(tab.items(), reverse=True):
    n = sum(p["found"] for _, p in t); print(f"{db:+.0f} dB: found {n} of {len(t)}")
    for label, f in (("speed below 1/2", lambda p: p["speed"] < .5), ("1/2 to 1", lambda p: .5 <= p["speed"] < 1), ("1 to 2", lambda p: p["speed"] >= 1), ("overloaded", lambda p: p["overloaded"]), ("not overloaded", lambda p: not p["overloaded"])):
        q = [p["found"] for s, p in t if f(p)]; print(f"   {label}: {sum(q)} of {len(q)}")
    print("   not found:", "; ".join(f"{p['file'].split('/')[-1][:16]} at {p['speed']:.2f} ({s:.2f})" for s, p in t if not p["found"]))
    print("   scores in order:", " ".join(f"{s:.2f}" for s in sorted(s for s, _ in t)))
