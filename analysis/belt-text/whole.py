"""whole.py WORK WORD... : do the places of a word (misfit under 6 steps) begin and end where strings do? Zero before and after, and the count 4 places before the string. Numbers only."""
import sys, pickle, warnings, numpy as np
warnings.simplefilter("ignore"); W = sys.argv[1]; H = [(n, len(s["M"]), np.nanmedian(s["M"], 0)) for n, s in enumerate(pickle.load(open(f"{W}/strands.pkl", "rb")))]
for w in sys.argv[2:]:
    c = np.array(list(w.encode()), float); L = len(c); a = c-c.mean(); hits = []
    for n, k, m in H:
        p = int(np.nanstd(m[1::2]) > np.nanstd(m[::2])); o = m[p::2]
        if len(o) < L+8: continue
        V = np.lib.stride_tricks.sliding_window_view(o, L); vm = V.mean(1); Q = V-vm[:, None]; g = np.clip(Q@a/((Q*Q).sum(1)+1e-9), 105, 145); b = np.clip(c.mean()-g*vm, -6, 6); e = np.sqrt(((g[:, None]*V+b[:, None]-c)**2).mean(1)); e[~np.isfinite(e)] = 99
        for j in np.flatnonzero(e < 6):
            if j < 6 or j+L+6 > len(o) or e[j] > np.nanmin(e[max(0, j-3):j+4]): continue
            x = g[j]*o+b[j]; z = x[j+L:j+L+40]; end = int(np.argmax(~(z > 24))) if (~(z > 24)).any() else 40; hits.append((n, k, float(e[j]), x[j-1], x[j-2], x[j-3], x[j-4], x[j-5], L+end))
    print(f"{w} ({L} letters): {len(hits)} places in {len({h[0] for h in hits})} strands")
    if hits: h = np.array(hits); print("   misfits", np.round(np.sort(h[:, 2]), 1)[:12], "| middle value 1, 2, 3 before %.0f %.0f %.0f, 4 before (count) %.0f, 5 before %.0f" % tuple(np.median(h[:, 3:8], 0)), "| whole string is", np.unique(h[:, 8].astype(int), return_counts=True)[0].tolist(), "letters, times", np.unique(h[:, 8].astype(int), return_counts=True)[1].tolist())
