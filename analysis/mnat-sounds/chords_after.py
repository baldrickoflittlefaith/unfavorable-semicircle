"""Claim C, C3b: do the notes of the chords already read stand out more after the inverted echo is undone? Usage: python -B chords_after.py > chords_after.txt"""
import numpy as np, echo_lib as e
R = 16000; T0 = 46; x = e.snd("RUN", T0, 99.4)
parts = [(48.6, 95.3, .376592), (95.4, 108.5, .375931), (108.5, 115.9, .376431), (115.9, 128.7, .375941), (128.7, 143.4, .376091), (143.4, 146, .375943)]
K = {"Gb": (6, 10, 1, 5), "Ab": (8, 0, 3, 6), "Fm": (5, 8, 0, 3), "Db": (1, 5, 8, 0), "Eb": (3, 6, 10, 1)}; A = ["Gb", "Ab", "Gb", "Fm"]; order = A + ["Db", "Eb"] * 4 + A * 3
def prof(y):                    # chord x 12: level of each note name, mean of the octaves, dB
    o = []
    for c in range(23):
        a = int((48.7 + 4.03 * c + .35 - T0) * R); w = y[a:a + int(3.4 * R)]; P = np.abs(np.fft.rfft(w * np.hanning(len(w)))) ** 2; q = np.fft.rfftfreq(len(w), 1 / R); v = [[] for _ in range(12)]
        for m in range(55, 91): f = 440 * 2 ** ((m - 69) / 12); k = (q > f * 2 ** (-20 / 1200)) & (q < f * 2 ** (20 / 1200)); v[m % 12].append(10 * np.log10(P[k].mean() + 1e-12))
        r = np.array([np.mean(z) for z in v]); o.append(r)
    return np.array(o)
def contrast(p, od): return np.mean([p[c][list(K[od[c]])].mean() - np.delete(p[c], list(K[od[c]])).mean() for c in range(23)])
def mix(shift, sign=1, times=1):
    y = np.zeros(len(x)); i = np.arange(len(x))
    for a, b, d in parts: s = slice(int((a - T0) * R), int((b - T0) * R)); y[s] = x[s] + sign * np.interp(i[s] - (times * d + shift) * R, i, x)
    return y
rg = np.random.default_rng(1)
def show(n, y): p = prof(y); v = contrast(p, order); sh = [contrast(p, list(rg.permutation(order))) for _ in range(1000)]; print(f"{n}: {v:.2f} dB | shuffled orders: mean {np.mean(sh):.2f}, highest {max(sh):.2f}, spreads above {(v - np.mean(sh)) / np.std(sh):.1f}"); return v
show("untouched", x); v = show("sum at the measured delays", mix(0)); show("less the copy two delays earlier", mix(0, -1, 2)); show("less the copy one delay earlier (wrong sign)", mix(0, -1))
o = [contrast(prof(mix(s)), order) for s in np.r_[np.linspace(-.075, -.004, 20), np.linspace(.004, .075, 20)]]; print(f"sum at 40 other delays: mean {np.mean(o):.2f}, highest {max(o):.2f}; at or above the measured delays: {sum(np.array(o) >= v)} of 40")
y = mix(0); print(f"level of the sum against the sound, 48.7 to 145 s: {10 * np.log10(y[int(2.7 * R):int(97 * R)].var() / x[int(2.7 * R):int(97 * R)].var()):+.2f} dB")
