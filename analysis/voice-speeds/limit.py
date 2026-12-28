"""The limit for the whole search, from chance windows with the characters played backward.  limit.py LOOKS BACKWARD.jsonl...
The highest 0.5% of the marks are taken as an exponential tail; the limit is where one look in 20 whole searches would lie."""
import json, sys
import numpy as np

looks = float(sys.argv[1]); rows = [(r["file"].split("/")[-1], x) for f in sys.argv[2:] for r in map(json.loads, open(f)) if "rows" in r for x in r["rows"]]
one, h = np.array([x[3] for _, x in rows]), np.array([x[4] for _, x in rows]); name = np.array([f for f, _ in rows])
print(f"{len(h)} looks, {len(set(name))} soundtracks; highest marks at one speed", np.sort(one)[::-1][:6].round(2), "at two neighboring speeds", np.sort(h)[::-1][:8].round(2))
for part in (.002, .005, .01):
    k = max(20, int(len(h) * part)); s = np.sort(h)[::-1]; u = s[k]; b = (s[:k] - u).mean()
    print(f"highest {part:.1%}: from {u:.3f}, falls by a factor 10 every {b * np.log(10):.3f}; reached once in {looks:.3g} looks: {u + b * np.log(k / len(h) * looks):.2f}; in 20 searches: {u + b * np.log(k / len(h) * looks * 20):.2f}")
for f in sorted(set(name), key=lambda f: -h[name == f].max())[:8]: print("  ", f[:40], (name == f).sum(), "looks, highest", h[name == f].max().round(2))
