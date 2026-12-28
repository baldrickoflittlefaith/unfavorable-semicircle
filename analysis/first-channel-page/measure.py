#!/usr/bin/env python3
"""The numbers on the page about the first channel: videos by part, by day (UTC) and by kind of sound, the quiet times, and the pace.

    nice python3 -B analysis/first-channel-page/measure.py > analysis/first-channel-page/measure.txt        (from the project folder)

Input: viewer/timeline/uploads.json and uploads.bin, made by viewer/timeline.py, which names the source of every time. 211 BRILL numbers were
never seen online (analysis/one-story/totals.py). 116 of them are known by number and are left out of the days here; the other 95, somewhere
from 29274 to 40220, are not known one by one, so the days of 22 to 25 February are too high by 95 in all."""
import collections, datetime as D, json
Z = lambda n: n >> 1 if not n & 1 else -((n + 1) >> 1)
S = [s for s in json.load(open("viewer/timeline/uploads.json")) if s["lane"] == "first"]; raw = open("viewer/timeline/uploads.bin", "rb").read()
def uploads(s):
    """[number, time, held] of every upload of a series"""
    p = s["at"]; t = n = 0; out = []
    def v():
        nonlocal p; x = k = 0
        while True:
            b = raw[p]; p += 1; x |= (b & 127) << k; k += 7
            if b < 128: return x
    for _ in range(s["n"]): t += Z(v()); n += Z(v()); out.append([n, t, None])
    i = 0
    while i < s["n"]:
        j = v(); k = raw[p]; p += 1
        for u in out[i:i + j]: u[2] = k & 1
        i += j
    assert sum(u[2] for u in out) == s["held"], s["id"]
    return out
utc = lambda t: D.datetime.fromtimestamp(t, D.timezone.utc)
rows = [(s["id"], *u) for s in S for u in uploads(s)]
rows = [r for r in rows if not (r[0] == "brill" and r[1] <= 29273 and not r[3])]; rows.sort(key=lambda r: r[2])
days = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0]))
for i, n, t, h in rows: c = days[utc(t).date()][i]; c[0] += 1; c[1] += h
if __name__ == "__main__":
    print("PARTS: issued, held, first and last upload (UTC)")
    for s in S: print(f"  {s['id']:10}{s['n']:8,}{s['held']:8,}   {utc(s['first']):%Y-%m-%d %H:%M:%S}   {utc(s['last']):%Y-%m-%d %H:%M:%S}")
    k = lambda f: (sum(s["n"] for s in S if f(s)), sum(s["held"] for s in S if f(s)))
    print("original series", k(lambda s: s["id"].startswith("season")), " BRILL", k(lambda s: s["id"] == "brill"), " the rest", k(lambda s: not s["id"].startswith("season") and s["id"] != "brill"), " all", k(lambda s: 1))
    print("online: 88,493 less 211 =", k(lambda s: 1)[0] - 211, "; not held:", k(lambda s: 1)[0] - 211 - k(lambda s: 1)[1])
    print("\nDAYS WITH UPLOADS:", len(days), "of", (max(days) - min(days)).days + 1)
    for d in sorted(days): print(" ", d, f"{sum(c[0] for c in days[d].values()):6,}", {i: tuple(c) for i, c in days[d].items()})
    print("\nQUIET TIMES of more than five days")
    for a, b in zip(rows, rows[1:]):
        if b[2] - a[2] > 5 * 86400: print(f"  {(b[2] - a[2]) / 86400:6.1f} days, from {utc(a[2]):%Y-%m-%d %H:%M} ({a[0]}) to {utc(b[2]):%Y-%m-%d %H:%M} ({b[0]})")
    print("\nLAST UPLOAD", utc(rows[-1][2]), rows[-1])
