"""figure.py OUT : two samples laid over each other, and where the rates lie between the quarter semitones. Reads matches.tsv. Both waves have the same band-pass, 80 to 950 Hz in ⊕BROTHER's pitches."""
import os, sys, csv, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from scipy.signal import butter, sosfiltfilt, resample_poly
H = os.path.dirname(os.path.abspath(__file__)); AU = os.environ["AU"]; BG = "#0c0c0c"; plt.style.use("dark_background"); plt.rcParams.update({"figure.facecolor": BG, "axes.facecolor": BG, "savefig.facecolor": BG, "font.size": 10, "axes.edgecolor": "#444", "text.color": "#ddd", "axes.labelcolor": "#bbb", "xtick.color": "#999", "ytick.color": "#999"})
A, B = "#3987e5", "#d95926"; FS = 8820; bp = butter(4, (80, 950), "band", fs=FS, output="sos"); R = [r for r in csv.DictReader(open(f"{H}/matches.tsv"), delimiter="\t") if r["kind"] == "FILE"]
def pair(track, ref, near):
    r = max((r for r in R if r["soundtrack"] == track and r["reference"].startswith(ref) and abs(float(r["speed"])/near-1) < .03), key=lambda r: float(r["likeness"])); s, t, L = float(r["speed"]), float(r["time"]), float(r["length"]); k, a = r["reference"].split(" "); a = float(a)+.004+float(r["ref_start"])
    y = np.load(f"{AU}/{track[:-1]}.npy", mmap_mode="r")[int((t-.1)*44100):int((t+L+.1)*44100), "LR".index(track[-1])]; y = sosfiltfilt(bp, resample_poly(np.asarray(y, float), 1, 5)); x = np.load(f"{AU}/{k[:-1]}.npy", mmap_mode="r"); i = int(max(0, a-.1*s)*44100); x = np.asarray(x[i:int((a+(L+.1)*s)*44100), "LR".index(k[-1])], float); F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/44100); F[f*s > 2300] = 0; u = np.fft.irfft(F, 8*len(x))*8
    n = int((L+.16)*FS); best = (0,)
    for q in s*np.exp(np.linspace(-.003, .003, 25)):
        z = sosfiltfilt(bp, np.interp((a-i/44100+(np.arange(n)/FS-.08)*q)*44100*8, np.arange(len(u)), u)); z = z[int(.08*FS):][:int(L*FS)]
        for o in range(int(.09*FS), int(.11*FS)): v = y[o:o+len(z)]; c = np.corrcoef(v, z)[0, 1]; best = max(best, (c, o, q, tuple(z), tuple(v)))
    c, o, q, z, v = best; z, v = np.array(z), np.array(v); return z/z.std(), v/v.std(), c, q, t, r
fig, ax = plt.subplots(3, 1, figsize=(11, 8.6), gridspec_kw={"height_ratios": [1, 1, .9]}); clock = lambda t: f"{int(t//60)}:{t % 60:04.1f}"
for a, (tr, ref, near, name, other) in zip(ax, (("BR13L", "RATEL", 1.009, "⊕BROTHER 13", "⊕RATE"), ("BR32L", "BE15L", .162, "⊕BROTHER 32", "⊕BELT 15"))):
    z, v, c, q, t, r = pair(tr, ref, near); x = np.arange(len(z))/FS*1000; m = x < 60; a.plot(x[m], v[m], color=A, lw=2, label=f"{name}, {clock(t)}"); a.plot(x[m], z[m], color=B, lw=2, ls=(0, (4, 2)), label=f"{other}, {clock(float(r['reference'].split()[1])+float(r['ref_start']))}, " + (f"played {q:.3f} times as fast" if q > .5 else f"slowed {1/q:.2f} times")); a.set_title(f"{name} and a sample of {other} that is very likely a file. Likeness of the full 0.15 s: {c:.2f}", loc="left", fontsize=10.5); a.set_yticks([]); a.set_xlabel("milliseconds"); a.set_ylim(-4.2, 5.6); a.legend(loc="upper right", ncol=2, frameon=False, fontsize=9); [a.spines[k].set_visible(False) for k in ("top", "right", "left")]; print(tr, r["reference"], round(c, 3), round(q, 4), t)
u = {}
for r in csv.DictReader(open(f"{H}/matches.tsv"), delimiter="\t"):
    k = (r["soundtrack"], round(float(r["time"])/.05))
    if float(r["clock"]) and float(r["likeness"]) > u.get(k, (0,))[0]: u[k] = (float(r["likeness"]), float(r["ladder_offset"]))
v = np.array([x[1] for x in u.values()]); a = ax[2]; n, *_ = a.hist(v, np.arange(-.125, .126, .01), color=A, rwidth=.85); a.axhline(len(v)/25, color="#aaa", lw=1, ls="--"); a.text(-.124, len(v)/25+max(n)*.03, "by chance", color="#aaa", fontsize=9); a.axvline(.113, color=B, lw=2, ls=(0, (4, 2))); a.text(.110, max(n)*.8, "expected if the whole sound\nhad been slowed 10 or 20 times", color="#ddd", fontsize=9, ha="right"); a.set_xlabel("semitones from the nearest quarter semitone under 44,100 values a second"); a.set_ylabel("places"); a.set_title(f"Rate of the values at {len(v):,} matching places in the soundtracks of ⊕BROTHER", loc="left", fontsize=10.5); [a.spines[k].set_visible(False) for k in ("top", "right")]
plt.tight_layout(); plt.savefig(sys.argv[1], dpi=110)
