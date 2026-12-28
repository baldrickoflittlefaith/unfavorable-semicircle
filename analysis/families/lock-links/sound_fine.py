"""Mark D: with one speed for the whole stretch, how far do the pieces stray from one straight line? 40 steps a second.
python3 -I analysis/families/lock-links/sound_fine.py"""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from sound import *
FINE = 4; dC, rC = power(wave(find("*DELOCK*"), 40)), power(wave(find("REDLOC*"), 42)); d = features(dC, 1 / FINE); best = (-9,)
for q in np.arange(1.500, 1.5451, .001):
    r = features(rC, q / FINE); m, st = match(d, Long(r, len(d)), need=60 * FPS * FINE); j = np.unravel_index(m.argmax(), m.shape); best = max(best, (float(m[j]), round(float(q), 4), int(j[1]) - 48, float(st[j[0]] / FPS / FINE * q)))
s, q, p, t0 = best; print(f"whole stretch: score {s:.3f}, REDLOC lasts {q:.3f} times as long, pitch {p / 2:+.1f} semitones, DELOCK 40 s = REDLOC {t0 + 42:.2f} s")
r = features(rC, q / FINE); L = Long(r, len(d)); n = SEC * FPS * FINE; off = []
for i in range(8):
    m, st = match(d[i * n:(i + 1) * n], L); k = m[:, p + 48]; j = int(k.argmax()); a = np.unravel_index(m.argmax(), m.shape); t = st[j] / FPS / FINE * q; o = t - t0 - i * SEC * q
    print(f"   DELOCK {40 + i * SEC}-{55 + i * SEC} s: best start at that pitch REDLOC {t + 42:.2f} s, {o:+.2f} s off the line, score {k[j]:.3f}; best at any pitch {(int(a[1]) - 48) / 2:+.1f} semitones, REDLOC {st[a[0]] / FPS / FINE * q + 42:.2f} s"); off.append(o)
g = [o for o in off if abs(o) < 1]; print(f"{len(g)} pieces within 1 s of the line; their spread (standard deviation) {np.std(g):.3f} s, widest {max(np.abs(g)):.3f} s")
