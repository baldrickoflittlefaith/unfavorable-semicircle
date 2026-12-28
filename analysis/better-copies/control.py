"""python -B control.py WORK: do the marks S2 and S3 rank copies of own sounds by their true error? Writes control.txt to standard output."""
import itertools, subprocess, sys
from pathlib import Path
import numpy as np
from scipy import signal
sys.path.insert(0, str(Path(__file__).parent)); from lib import *
W = Path(sys.argv[1]); W.mkdir(exist_ok=True); rng = np.random.default_rng(1); n = 60 * R; t = np.arange(n) / R
pink = np.cumsum(rng.standard_normal(n)) ; pink = signal.lfilter(*signal.butter(1, 60 / R * 2, "high"), pink); pink /= pink.std()
sounds = {"tones+noise": .15 * sum(np.sin(2 * np.pi * f * t * (1 + .02 * np.sin(t / 3))) for f in (220, 555, 1310, 3700)) + .02 * rng.standard_normal(n),
       "clipped": np.clip(3 * (pink * .2 + np.sin(2 * np.pi * 130 * t)), -.8, .8), "pink": .1 * pink, "white": .1 * rng.standard_normal(n)}
r = subprocess.run(["espeak-ng", "-w", str(W / "e.wav"), " ".join(f"The number {i} comes after {i - 1}, and before {i + 1}." for i in range(1, 40))]) if subprocess.run(["which", "espeak-ng"], capture_output=True).returncode == 0 else None
if r is not None: sounds["speech"] = sound(str(W / "e.wav"), 0, 60, 1)[:, 0]
enc = {"vorbis128": ("ogg", ["-c:a", "libvorbis", "-b:a", "128k"]), "vorbis72": ("ogg", ["-c:a", "libvorbis", "-b:a", "72k"]), "aac96": ("m4a", ["-c:a", "aac", "-b:a", "96k"]), "aac128": ("m4a", ["-c:a", "aac", "-b:a", "128k"]), "aac192": ("m4a", ["-c:a", "aac", "-b:a", "192k"]),
       "aac72": ("m4a", ["-c:a", "aac", "-b:a", "72k"]), "opus128": ("webm", ["-c:a", "libopus", "-b:a", "128k"])}
good = total = good3 = total3 = none3 = 0; sos = signal.butter(8, [500, 16000], "band", fs=R, output="sos")
for name, x in sounds.items():
    x.astype("<f4").tofile(W / "s.f32"); c = {}; err = {}
    for e, (ext, args) in enc.items():
        o = W / f"{e}.{ext}"; subprocess.run(ff + ["-y", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", str(W / "s.f32"), *args, str(o)], check=True)
        y = sound(str(o), 9, 32, 1)[:, 0]; a = x[10 * R:40 * R]; b, d, l = line_up(a, y, R); g = np.dot(a, b) / np.dot(b, b); D = signal.sosfiltfilt(sos, a - g * b); S = signal.sosfiltfilt(sos, a)
        c[e] = b; err[e] = 10 * np.log10((D ** 2).sum() / (S ** 2).sum())
    print(name, " ".join(f"{e} {v:.1f} dB edge {edge(spectrum(c[e]))};" for e, v in err.items()))
    for p, q in itertools.combinations(enc, 2):
        if abs(err[p] - err[q]) < 1: continue
        h = holes(c[p], c[q], min(edge(spectrum(c[p])), edge(spectrum(c[q])))); s = [100 * v / max(h[2], 1) for v in h[:2]]
        verdict = p if s[0] <= s[1] / 2 and s[1] - s[0] >= .5 else q if s[1] <= s[0] / 2 and s[0] - s[1] >= .5 else None; best = p if err[p] < err[q] else q
        total += verdict is not None; good += verdict == best; print(f"   {p} {s[0]:.2f}%  {q} {s[1]:.2f}%  mark says {verdict}, truth {best}{'' if verdict in (None, best) else '   WRONG'}")
    # S5: three copies, no original
    P = {(p, q): ((lambda g: signal.sosfiltfilt(sos, c[p] - g * c[q]))(np.dot(c[p], c[q]) / np.dot(c[q], c[q])) ** 2).sum() for p, q in itertools.combinations(enc, 2)}; T = 10 * np.log10((signal.sosfiltfilt(sos, x[10 * R:40 * R]) ** 2).sum())
    d = lambda p, q: P.get((p, q), P.get((q, p)))
    for A, B, C in itertools.combinations(enc, 3):
        e = {u: (d(u, v) + d(u, w) - d(v, w)) / 2 for u, v, w in ((A, B, C), (B, A, C), (C, A, B))}
        for p, q in itertools.combinations(e, 2):
            if abs(err[p] - err[q]) < 1: continue
            if min(e[p], e[q]) <= 0: none3 += 1; continue
            z = 10 * np.log10(e[p] / e[q])
            if abs(z) >= 1: total3 += 1; good3 += (z < 0) == (err[p] < err[q])
print(f"S3 RIGHT {good} of {total} pairs in which the mark decides")
print(f"S5 RIGHT {good3} of {total3} pairs in which the mark decides; {none3} cannot tell")
