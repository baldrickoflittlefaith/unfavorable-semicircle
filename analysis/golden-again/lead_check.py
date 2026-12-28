"""lead_check.py OUT : check by the lead, own code, on the values read from GOLDEN. Is "Cortana" there, two bytes a letter?
Each word is laid on every place of all runs; error = root mean square of value less byte over its 14 bytes. The control is every other order of the same seven letters with a capital first (359 orders), so length, letters and zeros are equal.
Said beforehand: PASS if "Cortana" has at least 10 places with an error under 2 and more than three times as many as the best other order. A public word surely there, "AppReadiness", is counted beside it. Only counts are printed."""
import sys, glob, itertools, numpy as np
V = [np.nan_to_num(np.load(f)["v"].astype(float), nan=999.) for f in sorted(glob.glob(sys.argv[1]+"/fit_*.npz"))]
def places(w):
    b = np.frombuffer(w.encode("utf-16le"), "u1").astype(float); return sum(int((np.sqrt(((np.lib.stride_tricks.sliding_window_view(v, len(b))-b)**2).mean(1)) < 2).sum()) for v in V if len(v) > len(b))
print("runs", len(V), "values", sum(map(len, V)))
O = sorted({"C"+"".join(p) for p in itertools.permutations("ortana")}-{"Cortana"}); c = {}
S = np.concatenate([np.r_[v, np.full(30, 999.)] for v in V]); W = np.lib.stride_tricks.sliding_window_view(S, 14); z = np.sqrt((W[:, 1::2]**2).mean(1)); W = W[z < 4][:, ::2]; print("places with zeros between:", len(W))
f = lambda w: int((np.sqrt((((W-np.frombuffer(w.encode(), "u1"))**2).sum(1))/14) < 2).sum())      # zeros' own error left out: the same for all orders
n = f("Cortana"); c = sorted((f(w) for w in O), reverse=True); print("Cortana", n, "| other orders:", len(O), "best", c[:5], "| AppReadiness", places("AppReadiness")); print("PASS" if n >= 10 and n > 3*c[0] else "not passed")
# ADDED after the result above: how closely do the words fit? Counts at limits 1.5, 1.0 and 0.8, and for the best 23 places of each order the error of their average.
E_ = lambda w: np.sqrt((((W-np.frombuffer(w.encode(), "u1"))**2).sum(1))/7)
R = {w: E_(w) for w in ["Cortana"]+O}
for lim in (2.5, 2., 1.5, 1.2, 1.): k = {w: int((e < lim).sum()) for w, e in R.items()}; o = sorted((k[w] for w in O), reverse=True); print(f"added: error of the letters under {lim}: Cortana {k['Cortana']}, best other orders {o[:4]}, orders at or above Cortana {sum(v >= k['Cortana'] for v in o)} of {len(O)}")
def av(w): i = np.argsort(R[w])[:23]; m = np.median(W[i], 0); return float(np.abs(m-np.frombuffer(w.encode(), "u1")).max())
a = {w: av(w) for w in R}; o = sorted(a[w] for w in O); print("added: largest error of a letter in the median of the best 23 places: Cortana", round(a["Cortana"], 2), "| best other orders", np.round(o[:4], 2), "| orders as good", sum(v <= a["Cortana"] for v in o))
