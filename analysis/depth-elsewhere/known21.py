"""Known case (3) again with 21 s cuts, the length of 574016's recording, and case (2) against the clips' own labels.  python -B known21.py LONG_SND.npz"""
from lib import *; import csv
a = dec("one-offs/first-channel/♐DELOCK-NtbGMcq_dbo.mp4", ch=1)[0]; t = np.arange(20, 146, 7.); Q = np.stack([a[int(s*R):int((s+21)*R)] for s in t]); k = len(t); both = np.concatenate([Q, Q[:, ::-1]])
for nm, f in (("REDLOC", "one-offs/second-channel/REDLOC-xYmtkMeqjxk.webm"), ("RETIO, unrelated", "one-offs/second-channel/RETIO-80pIrtSdFsU.webm")):
    G = feat(torch.tensor(dec(f, 0, 300, ch=1), device=D)); best = np.zeros((2*k, 4))
    for sem in SPEEDS:
        T, off = make_templates(both, sem)
        if T.shape[-1] > G.shape[-1]: continue
        v, i = shape_scores(T, off, G, 8192); v = v[..., 0].cpu().numpy(); i = i[..., 0].cpu().numpy(); r = v.argmax(0); z = v.max(0); u = z > best[:, 0]; best[u] = np.stack([z, i[r, np.arange(2*k)]/20, np.full(2*k, 2**(sem/12)), r-12.], 1)[u]
    print(nm, "| best backwards %.3f" % best[k:, 0].max(), "| forwards (from s in DELOCK, score, at s, times as fast, semitones):"); print("   ", [(float(s), *[round(float(q), 2) for q in b]) for s, b in zip(t, best)])
