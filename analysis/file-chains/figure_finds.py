"""figure_finds.py: the ten places found in LOCUS: heights read (second.py's own values) against the heights the text ought to have. A slow drift (running line over 15 letters of the difference) is taken off; "one lower" allowed."""
import sys, io, contextlib, pathlib, glob, struct, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
H = pathlib.Path(__file__).resolve().parent; A = H.parents[1]/"archive-org/unfavorablesemicircle_201912/youtube2"; src = (H/"second.py").read_text(); tb = []
for q in range(256):
    for _ in range(8): q = (q >> 1) ^ (0xEDB88320 if q & 1 else 0)
    tb.append(q)
XM, MA, CO = '<?xml version="1.0" encoding="UTF-8"?>', '<assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0">', " Copyright 1995-"
L = [(2, .5, "This program cannot be run in DOS mode."), (2, 13755.1, MA), (2, 19942.5, MA), (11, 2525.1, XM), (11, 11873.0, XM), (6, 7506.0, CO), (6, 7647.3, "hex:"+struct.pack("<48I", *tb[:48]).hex()), (6, 7685.2, XM), (6, 8960.2, CO), (6, 15260.0, MA)]
B = "#0c0c0c"; fig, ax = plt.subplots(5, 2, figsize=(15, 13), dpi=110, facecolor=B); clk = lambda t: "%d:%02d:%02d" % (t//3600, t//60 % 60, t % 60)
for a, (k, t, x) in zip(ax.T.flat, L):
    sys.argv = ["s", glob.glob(str(A/f"*LOCUS {k}-*"))[0], str(t), x]; g = {}
    with contextlib.redirect_stdout(io.StringIO()): exec(src, g)
    i = int(g["o"][0]); D, q = g["W"][int(g["M2"][i].argmin())]; h, h1 = g["h"], g["h1"]; w = g["V"][D][q::2][i:i+len(h)]; d = np.full(len(h), np.median(w-h)); N = min(15, len(h)-1 | 1)
    for _ in range(12): e = np.where(np.abs(w-d-h1) < np.abs(w-d-h), h1, h); d = g["savgol_filter"](np.clip(w-e, -30, 30), N, 1)
    n = min(len(h), 73); j = np.arange(n); a.set_facecolor(B); a.vlines(j, 0, h[:n], color="#3987e5", lw=5, alpha=.55, label="height the byte ought to have"); a.plot(j, (w-d)[:n], "o", ms=4, c="#f0a35e", label="height read in the sound"); a.axhline(0, color="#444444", lw=.7)
    a.set_title(f"LOCUS {k}, {clk(t)}: "+("CRC-32 table, first 73 of 192 bytes compared" if x[:4] == "hex:" else x), color="#dddddd", fontsize=9, loc="left"); a.set_xticks(j[::1] if x[:4] != "hex:" else []); a.set_xticklabels(list(x)[:n] if x[:4] != "hex:" else [], fontsize=7, family="monospace"); a.tick_params(colors="#a0a0a0", length=0)
    for s in a.spines.values(): s.set_visible(False)
ax[0, 0].legend(loc="upper left", frameon=False, labelcolor="#d0d0d0", fontsize=8); fig.supylabel("height, in 1/128 of full", color="#c0c0c0", fontsize=10); fig.tight_layout(); fig.savefig(H/"finds.png", facecolor=B)
