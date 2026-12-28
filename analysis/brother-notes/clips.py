"""Two clips and two figures.   WORK=.. python -B clips.py"""
from lib import *; import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, subprocess, voices
SF = 44100; X = {v: RL.dec(path(v), SF).astype(float) for v in (5, 4, 15, 45, 16)}; R = RL.dec(path("RATE"), SF).astype(float); C = 180 * SF
def mp3(name, parts):
    z = []; 
    for y in parts: y = y / np.sqrt((y ** 2).mean()) * 10 ** (-27 / 20); w = int(.02 * SF); y = y.copy(); y[:, :w] *= np.linspace(0, 1, w); y[:, -w:] *= np.linspace(1, 0, w); z += [y, np.zeros((2, SF // 2))]
    a = np.concatenate(z, 1); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SF), "-ac", "2", "-i", "-", "-map_metadata", "-1", "-fflags", "+bitexact", "-b:a", "160k", str(D / name)], input=a.T.clip(-.95, .95).astype("<f4").tobytes()); print(name, "%.1f s, level %.1f dB" % (a.shape[1] / SF, 20 * np.log10(np.sqrt((a ** 2).mean()))))
mp3("brother-5-then-4-and-15-then-45.mp3", [np.c_[X[a][:, C - 7 * SF:C], X[b][:, :7 * SF]] for a, b in ((5, 4), (15, 45))])
t16, tR = 35.0, None                             # one round of 35 beats in 16 and the same round in RATE's part 1, from align-16-RATE-part1.txt: window from 30 s stands in RATE from 25.12 s at factor 1.144
a = 34.73 - .1; r = 25.12 + (a - 30) * 1.144; mp3("same-round-brother-16-then-rate.mp3", [X[16][:, int(a * SF):int((a + 35 * .4402) * SF)], R[:, int(r * SF):int((r + 35 * .5033) * SF)]]); print("16 from %.2f s, RATE from %.2f s" % (a, r))
plt.rcParams.update({"font.size": 12, "figure.facecolor": "#0c0c0c", "axes.facecolor": "#0c0c0c", "savefig.facecolor": "#0c0c0c", "text.color": "#e6e6e6", "axes.labelcolor": "#e6e6e6", "xtick.color": "#b8b8b8", "ytick.color": "#b8b8b8", "axes.edgecolor": "#555"})
V, mem = voices.voices(W / "notes-16-0.40.tsv"); B = voices.load(W / "with-16-RATE.tsv"); ks = sorted(V, key=lambda k: -len(V[k]))[:12]; fig, ax = plt.subplots(2, 1, figsize=(12, 7.6), sharex=True, sharey=True); a0 = a + .1; r0 = r + .1 * 1.144
for n, k in enumerate(ks):
    for x, N_, o, u in ((ax[0], V[k], a0, .4402), (ax[1], B.get(k, []), r0, .5033)):
        other = {(round((t - (r0 if u < .5 else a0)) / (.5033 if u < .5 else .4402) * 4), s) for t, s in (B.get(k, []) if u < .5 else V[k])}
        for t, s in N_:
            b = (t - o) / u
            if -.3 < b < 35.5: x.barh(n, .8, left=b, height=.7, color="#4aa3ff" if any((round(b * 4) + e, s) in other for e in (-1, 0, 1)) else "#ff9d3c"); x.text(b + .4, n, str(s), ha="center", va="center", fontsize=7, color="#0c0c0c")
for x, l in zip(ax, ("⊕BROTHER 16 from %.1f s, beat 0.440 s" % a0, "⊕RATE from %.1f s, beat 0.503 s" % r0)): x.set_title(l, loc="left"); x.set_yticks(range(len(ks))); x.set_yticklabels(["sample %d" % (n + 1) for n in range(len(ks))]); x.invert_yaxis() if x is ax[0] else None
ax[1].set_xlabel("beats. Blue: the same note is in the other soundtrack; orange: it is not. Numbers: semitones"); plt.tight_layout(); plt.savefig(D / "same-score.png", dpi=90)
