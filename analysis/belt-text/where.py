"""where.py WORK : in which soundtracks does the 22-letter name stand? Each alternating sound by itself, not averaged. A place counts at a likeness of 0.9 to the name, height free, with a zero before and after; control: 2,000 orders of the letters."""
import sys, pickle, collections, numpy as np
W = sys.argv[1]; A, _, _ = pickle.load(open(f"{W}/groups.pkl", "rb")); c = np.array(list(b"FindInBlueprintManager"), float); rng = np.random.default_rng(3); P = np.array([c]+[rng.permutation(c) for _ in range(2000)]); P = P-P.mean(1, keepdims=True); P /= np.linalg.norm(P, axis=1, keepdims=True); T = collections.defaultdict(list); tot = np.zeros(2001, int); snd = collections.Counter()
for x in A:
    o = x["o"]/np.quantile(x["o"], .99)
    if len(o) < 30: continue
    V = np.lib.stride_tricks.sliding_window_view(o, 22)[1:-1]; k = (o[:len(V)] < .25) & (o[23:23+len(V)] < .25) & (V.min(1) > .3)
    if not k.any(): continue
    Q = V[k]-V[k].mean(1, keepdims=True); Q /= np.linalg.norm(Q, axis=1, keepdims=True); h = Q@P.T >= .9; tot += h.sum(0); snd[x["track"]] += h[:, 0].any()
    for i in np.flatnonzero(k)[h[:, 0]]: T[x["track"]].append(round(x["start"]+(2*i+x["p"])/x["rate"], 1))
print("places", tot[0], "| best of 2,000 orders", tot[1:].max(), "| sounds that hold it", sum(snd.values()), "of", len(A))
for k, v in sorted(T.items()): v = sorted(set(np.floor(v))); print(k, "sounds", snd[k], "| seconds of the video:", [int(q) for q in v][:40])
