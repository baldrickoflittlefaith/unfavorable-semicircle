"""The lead's own count: how long is the pause at each single missing NIL number, against the middle of the 50 ordinary pauses around it? python3 -B lead_check.py"""
import re, statistics as st
D = {int(n): ((int(t) >> 22) + 1288834974657) / 1000 for v, n, t in re.findall(r"ext_tw_video/(\d+)/.*?</td><td>(\d+)</td>.*?status/(\d+)'", open("analysis/tweets/nil.html", encoding="utf-8", errors="replace").read())}
K = sorted(D); g = [(b, D[b] - D[a], b - a) for a, b in zip(K, K[1:])]; ref = {b: d for b, d, n in g if n == 1}
o = [(d / st.median([ref[k] for k in range(b - 25, b + 26) if k in ref]), b - 1) for b, d, n in g if n == 2]
print(len(K), "tweets; single gaps", len(o), "; within 0.25 of double", sum(abs(r - 2) <= .25 for r, _ in o), "; others (times the usual, missing number)", [(round(r, 2), b) for r, b in o if abs(r - 2) > .25])
