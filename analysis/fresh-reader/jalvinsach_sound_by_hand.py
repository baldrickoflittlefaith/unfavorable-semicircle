"""JALVINSACH's sound with only the words of its page: the rate, the three starts, the two sounds, the handshake.
FOLDER holds jal.s16 (ffmpeg -nostdin -i JALVINSACH.webm -map 0:a -f s16le jal.s16 </dev/null; 44,100 a second, one channel)
and zuf.f32 (the same for ZUFCHO, -f f32le; RATE a second, CHANNELS as the file has them).      python -B jalvinsach_sound_by_hand.py FOLDER RATE CHANNELS"""
import sys
import numpy as np
from numpy.fft import rfft, irfft
F, rate, ch = sys.argv[1] + '/', int(sys.argv[2]), int(sys.argv[3]); x = np.memmap(F + 'jal.s16', '<i2', 'r'); R = 44100; print('length %.2f s' % (len(x) / R)); like = lambda a, b: float(np.corrcoef(a, b)[0, 1])
at = lambda t, n: np.asarray(x[int(t * R):int(t * R) + int(n * R)], float)
print('== RATE: strength of the changes that keep step with a clock'); d = abs(np.diff(at(600, 60))); n = np.arange(len(d)); c = d - d.mean()
s = lambda f: abs((d * np.exp(-2j * np.pi * f * n / R)).sum()) / d.sum()
v = abs(rfft(c, 2 ** 24)); g = np.arange(len(v)) * R / 2 ** 24; w = (g > 900) & (g < 1000); f0 = g[w][int(v[w].argmax())]; f = max((f0 + k * .0004 for k in range(-8, 9)), key=s); print('  best clock between 900 and 1,000 a second %.4f (%.2f); page 933.5705 (%.2f); 5 away %.3f' % (f, s(f), s(933.5705), s(f + 5)))
f = 933.5705; ph = np.angle((d * np.exp(-2j * np.pi * f * n / R)).sum()); print('== STARTS')
def find(t, n, near, width):
    a, b = at(t, n), at(near - width, n + 2 * width); a = a - a.mean(); N = 2 ** int(np.ceil(np.log2(len(b)))); c = irfft(rfft(b, N) * np.conj(rfft(a, N)), N)[:len(b) - len(a) + 1]; i = int(c.argmax()); return int((near - width) * R) + i - int(t * R), like(a, b[i:i + len(a)])
D = []
for one, two in ((90, 3699.8), (3699.8, 7354)): q = [find(one + k, 20, two + k, 4) for k in (100, 400, 700)]; D.append(q[0][0]); print('  second start less first, three places: ', ['%.4f s, likeness %.2f' % (a / R, b) for a, b in q])
print('== TWO SOUNDS'); top = 31300
print('  share of samples at full height, at zero, at half height from 10:00: ', [round(float(np.mean(abs(abs(at(600, 60)) - h) < 3000)), 2) for h in (top, 0, top / 2)], '| from 1:00:00, one sound alone:', [round(float(np.mean(abs(abs(at(3600, 60)) - h) < 3000)), 2) for h in (top, 0, top / 2)])
both = opp = wb = wo = 0
for k in range(0, 3400, 200):
    a = np.asarray(x[(100 + k) * R:(100 + k + 60) * R], int); 
    for m in (0, R): b = np.asarray(x[(100 + k) * R + D[0] + m:(100 + k + 60) * R + D[0] + m], int); u = (abs(a) > 20000) & (abs(b) > 20000); o = u & (a * b < 0); both, opp, wb, wo = (both + u.sum(), opp + o.sum(), wb, wo) if m == 0 else (both, opp, wb + u.sum(), wo + o.sum())
print('  17 minutes of the hour: both playings at full height %d, opposite %d; one second wrong: opposite %.0f%%' % (both, opp, 100 * wo / wb))
ti = ((np.arange(int(950 * f)) + .5) * R / f - 0).astype(int)
def ticks(start, count): 
    best = None
    for o in range(0, 48, 3): i = (start + o + np.arange(count) * R / f).astype(int); y = np.asarray(x[i], float) / 15650; r = abs(y - y.round()).mean(); best = min(best or (9, 0, 0), (r, o, 0)); 
    i = (start + best[1] + np.arange(count) * R / f).astype(int); return i
i = ticks(7400 * R, int(600 * f)); lv = lambda i: np.rint(np.asarray(x[i], float) / 15650).astype(int); p3, p2, p1 = lv(i), lv(i - D[1]), lv(i - D[1] - D[0]); two = np.where(abs(p1) == 2, p1 // 2, np.where(abs(p2) == 2, p2 // 2, 0)); k = (two != 0) & (abs(p3) == 2)
print('  values where A is known from two playings %.0f%%; where the third playing says it too: agree %d of %d' % (100 * np.mean(two != 0), (two == p3 // 2)[k].sum(), k.sum()))
A = np.where(two, two, np.where(abs(p3) == 2, p3 // 2, 0)); B1 = p1 - A; print('  B as the rest, where A is known: only two heights in %.1f%%' % (100 * np.mean(abs(B1[A != 0]) == 1)), '| likeness of A and B %.2f' % like(A[A != 0], B1[A != 0]))
print('== HANDSHAKE'); z = np.fromfile(F + 'zuf.f32', '<f4').reshape(-1, ch)[:, -1].astype(float); z = z[int(2.81 * rate):int(3.80 * rate)]
for name, t in (('beginning', 2.), ('end', 8302.)):
    i = ticks(int(t * R), int(20 * f)); y = lv(i).astype(float)
    for r in (48000, 44100):
        w = np.interp(np.arange(0, len(z) / rate, 1 / r), np.arange(len(z)) / rate, z); N = 2 ** 17; u = y - y.mean(); c = irfft(rfft(w, N) * np.conj(rfft(u, N)), N)[:len(w) - len(u)]; o = int(c.argmax()); seg = w[o:o + len(u)]; q = abs(y) == 2
        print('  %s, %d values a second: place %.3f s, likeness %.2f on all values, %.2f where the sum is at full height, same side %.1f%% of %d' % (name, r, o / r, like(seg, y), like(seg[q], y[q]), 100 * np.mean(np.sign(seg[q]) == np.sign(y[q])), q.sum()))
