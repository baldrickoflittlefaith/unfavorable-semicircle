"""make_run.py LETTERS.npz KEY.npy KINDS.npz BYTES.npz KERNEL.npy : one-run.png, join.png and run-a-to-i.mp3 of the page. The averages are those of analysis/holdout-file/letters.py; sorts from sorts.txt."""
import sys, re, subprocess, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
sys.path[:0] = ["analysis/shorter-pages", "analysis/holdout-page"]; import kit as k, join_wave as J
O = "analysis/holdout-page/"; AL = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ "; srt = {m[1]: int(m[2]) for m in re.finditer(r"'(.)' (\d)", open(O+"sorts.txt").read())}
C = {0: k.GREEN, 1: k.ORANGE, 2: k.BLUE}; im, d = k.sheet(560); b, x0, y0 = 68, 10, 14
for i, c in enumerate(AL):
    r, q = divmod(i, 14); x, y = x0+q*70, y0+r*88; on = c in srt; d.rectangle([x, y, x+b, y+76], fill=C[srt[c]] if on else "#1b1b1b", outline="#555555"); d.text((x+b/2, y+54), c if c != " " else "space", font=k.font(44 if c != " " else 22), fill="#0c0c0c" if on else "#777777", anchor="ms")
for i, (c, t) in enumerate(((k.ORANGE, "one quiet half in every group of four values"), (k.BLUE, "both halves quiet"), (k.GREEN, "neither half quiet"), ("#1b1b1b", "does not occur in the text"))): y = 392+i*42; d.rectangle([x0, y-26, x0+34, y+4], fill=c, outline="#555555"); d.text((x0+52, y), t, font=k.font(34), fill=k.INK, anchor="ls")
im.save(O+"one-run.png", optimize=True)
plt.rcParams.update({"figure.facecolor": k.BG, "axes.facecolor": k.BG, "savefig.facecolor": k.BG, "text.color": k.INK, "axes.labelcolor": k.INK, "xtick.color": k.INK, "ytick.color": k.INK, "axes.edgecolor": "#555555", "font.size": 25, "font.family": "Noto Sans"})
cut = lambda c: J.A[J.I[c]][J.B0[J.I[c]]:J.B0[J.I[c]]+J.L[J.I[c]]]; n = 133; fig, ax = plt.subplots(2, 1, figsize=(10, 9), sharex=True, sharey=True)
for a, y, t in ((ax[0], "p", "The end of o, then the beginning of p"), (ax[1], "e", "The end of o, then the beginning of e")): a.plot(np.arange(-n, 0)/44.1, cut("o")[-n:], color=k.INK, lw=3); a.plot(np.arange(n)/44.1, cut(y)[:n], color=k.ORANGE, lw=3); a.axvline(0, color=k.BLUE, lw=2); a.set_title(t, loc="left", fontsize=27); a.set_ylim(-1.3, 1.3); a.set_yticks([-1, 0, 1]); a.set_xlim(-3, 3)
ax[1].set_xlabel("thousandths of a second from the join"); fig.subplots_adjust(left=.1, right=.96, top=.93, bottom=.12, hspace=.28); plt.savefig(O+"join.png", dpi=100)
y = np.concatenate([cut(c) for c in "abcdefghi"])*.3; subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", "44100", "-ac", "1", "-i", "-", "-b:a", "80k", "-map_metadata", "-1", O+"run-a-to-i.mp3"], input=y.astype("<f4").tobytes(), check=True); print(len(y)/44100)
