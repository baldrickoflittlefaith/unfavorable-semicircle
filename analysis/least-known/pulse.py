"""LANYARD: how long is the bass pulse, and does the picture change with it? And do LONE and RETIO share WINGSET's beat?
Marks, written before the first run. Pulse: loudness below 150 Hz in 10 ms steps; its length from the likeness with itself near 1, 2, 5, 10, 20, 40 and 80 pulses, starting at 0.667 s.
 Picture: change from each of the 450 frames to the next (mean over all pixels), from frame 16 on. A picture pulse = its likeness with itself is highest at 10 frames (0.667 s) among 3 to 40 frames.
 A link = the likeness of change and bass loudness is reached or beaten in under 5% of all shifts of the picture against the sound (first 30 s, wrapping round).
 LONE, RETIO: loudness as in beat.py; the same beat = highest peak from 1.5 to 2.5 s within 1% of 1.911 s and at 0.2 or more.
Run in the project folder: nice python3 -B analysis/least-known/pulse.py > analysis/least-known/pulse.txt"""
import sys; sys.path.insert(0, 'analysis/least-known')
from measure import *
like = lambda a, b: float(np.corrcoef(a, b)[0, 1])
f = glob.glob(O + '*LANYARD-*')[0]; x = sound(f, 1)[:, 0]; n = len(x); X = np.fft.rfft(x); X[np.fft.rfftfreq(n, 1 / 44100) > 150] = 0; b = np.fft.irfft(X, n)
k = n // 441; e = np.maximum(10 * np.log10((b[:k * 441].reshape(k, 441) ** 2).mean(1) + 1e-12), -60); P = .667
for m in (1, 2, 5, 10, 20, 40, 80):
    c = round(m * P * 100); w = 15; r, d = max((like(e[:-j], e[j:]), j) for j in range(c - w, c + w + 1)); P = d / 100 / m; print('LANYARD bass:', m, 'pulses, best at', d / 100, '=', round(P, 4), 'each, likeness', round(r, 2))
p = frames(f, 50).astype(np.float32); d = np.abs(np.diff(p, axis=0)).mean((1, 2, 3))[15:]
v = sorted(((round(like(d[:-j], d[j:]), 2), j) for j in range(3, 41)), reverse=True); print('LANYARD picture change, like itself after (frames): best', v[:5], '| after 10 frames', [q for q, j in v if j == 10][0])
s = np.array([(b[int(i * 2940):int(i * 2940) + 2940] ** 2).mean() for i in range(16, 450)]); s = 10 * np.log10(s + 1e-12)[:len(d)]; r0 = like(d[:len(s)], s); sh = np.array([like(np.roll(d[:len(s)], j), s) for j in range(1, len(s))])
print('LANYARD change against bass: likeness', round(r0, 3), '| shifts as high or higher', round(100 * float((sh >= r0).mean()), 1), '%')
from beat import loud
for name in ('LONE', 'RETIO'):
    f = glob.glob(O + name + '-*')[0]; e = loud(sound(f, channels(f))[:, 0]); r, j = max((like(e[:-j], e[j:]), j) for j in range(150, 251)); print(name, 'highest from 1.5 to 2.5 s:', round(r, 2), 'at', j / 100, 's')
