"""melody.tsv, melody.txt, the clips and phrase.png.   python -B clips.py"""
import csv, collections; import lib as L; L.SR = 44100; from lib import *; import scipy.signal as ss, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
SR = 44100; A = dec(RATEF, SR); PH = {1: 30.49, 2: 220.49, 3: 475.04}; BT = {1: .503, 2: B2, 3: B3}; N = collections.defaultdict(dict); Q = collections.defaultdict(dict)
for f in ("notes-part1.tsv", "notes.tsv"):
    for r in csv.DictReader(open(D / f), delimiter="\t"):
        if r["sample"] == "A00": k = (int(r["part"]), int(r["beat"])); s = int(r["semitone"]); N[k][s] = max(N[k].get(s, 0), float(r["times_backwards"])); Q[k][s] = max(Q[k].get(s, 0), float(r["likeness"]))
with open(D / "melody.tsv", "w") as f:
    print("part", "beat", "seconds", "semitone", "likeness", "times_backwards", "certainty", sep="\t", file=f); [print(p, b, "%.2f" % (PH[p] + b * BT[p]), s, "%.3f" % Q[p, b][s], "%.2f" % v, "certain" if v >= 2 else "very likely", sep="\t", file=f) for (p, b) in sorted(N) for s, v in sorted(N[p, b].items())]
for t in (220.49, 224.501, 237.535): e = np.array([A[1 if t != 224.501 else 0][int((t + k * .01) * SR):int((t + k * .01 + .01) * SR)].std() for k in range(-5, 140)]); on = np.flatnonzero(e > .1 * e.max()); print("note alone at %.2f s: sounds from %+.2f to %+.2f s" % (t, on[0] * .01 - .05, on[-1] * .01 - .04))
s0 = A[1][int(237.535 * SR):int(238.625 * SR)].astype(float); fd = int(.005 * SR); s0[:fd] *= np.linspace(0, 1, fd); s0[-fd:] *= np.linspace(1, 0, fd)
def rebuilt(p, a, b):
    y = np.zeros(int((b - a + 3) * BT[p] * SR))
    for k in range(a, b + 1):
        for s in N.get((p, k), {}): q = ss.resample(s0, int(len(s0) / 2 ** (s / 12))); i = int((k - a) * BT[p] * SR); y[i:i + len(q)] += q[:len(y) - i]
    return y
def even_loud(x): X = ss.sosfiltfilt(ss.butter(4, 60, "high", fs=SR, output="sos"), x); e = np.sqrt(ss.oaconvolve(X ** 2, np.ones(SR // 2) / (SR // 2), "same").clip(1e-9)); return X / np.maximum(e, .15 * e.max())
def mp3(name, *parts):
    z = []
    for y in parts: y = y / np.sqrt((y ** 2).mean()) * .07; w = int(.02 * SR); y[:w] *= np.linspace(0, 1, w); y[-w:] *= np.linspace(1, 0, w); z += [y, np.zeros(SR // 2)]
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-map_metadata", "-1", "-fflags", "+bitexact", "-b:a", "128k", str(D / name)], input=np.concatenate(z).clip(-.95, .95).astype("<f4").tobytes())
SPAN = {2: (67, 88), 3: (35, 56)}
for p, (a, b) in SPAN.items():
    t0 = PH[p] + a * BT[p]; t1 = PH[p] + (b + 1) * BT[p]; x = A[:, int(t0 * SR):int(t1 * SR)].astype(float); mp3("part%d-as-posted-then-main-sample.mp3" % p, even_loud(x.mean(0)), rebuilt(p, a, b)); print("part %d clip: %.2f to %.2f s" % (p, t0, t1))
plt.rcParams.update({"font.size": 13, "figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "savefig.facecolor": "#0c0c0c", "text.color": "#e6e6e6", "axes.labelcolor": "#e6e6e6", "xtick.color": "#b8b8b8", "ytick.color": "#b8b8b8", "axes.edgecolor": "#555"})
fig, ax = plt.subplots(2, 1, figsize=(12, 6.4), sharex=True)
for x, (p, o) in zip(ax, ((2, 67), (3, 35))):
    q = 2 if p == 3 else 3; other = {(b - {2: 67, 3: 35}[q], s) for (pp, b), v in N.items() if pp == q for s in v}
    for (pp, b), v in N.items():
        if pp == p and -4 <= b - o <= 41:
            for s in v: x.barh(s, .92, left=b - o, height=.75, color="#4aa3ff" if (b - o, s) in other else "#ff9d3c")
    x.axvspan(0, 39, color="#ffffff", alpha=.05, lw=0); x.set_ylim(-5.5, 6); x.set_yticks([-3, -1, 2, 5]); x.set_ylabel("Pitch, semitones"); x.set_title("Part %d, a beat of %.4g s, from %.1f s" % (p, BT[p], PH[p] + o * BT[p]), loc="left"); x.grid(axis="x", alpha=.12); [x.spines[w].set_visible(False) for w in ("top", "right")]
ax[1].set_xlim(-4, 42); ax[1].set_xlabel("Beats from the start of the common phrase. Blue: the same note in both parts. Orange: in this part only"); plt.tight_layout(); plt.savefig(D / "phrase.png", dpi=90)
