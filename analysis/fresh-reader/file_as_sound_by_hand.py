"""A soundtrack turned back into a file, from the words of the page
wiki/pages/sound/audio-composites.md alone (version of 25 December 2026, before its rewriting).
Used from the page: fire effect in 917263, one byte a value (unsigned), left and right in turn,
5,000 values a second in each channel. Everything marked 'mine' was not on the page.
Run from the project folder: python3 -B analysis/fresh-reader/file_as_sound_by_hand.py"""
import glob, subprocess
import numpy as np
SOUND = glob.glob('archive-org/first-channel-clips/original/*917263*')[0]
FILE = 'analysis/season15/ue4/genuine/Blueprint_Effect_Fire.uasset'
RATE, HZ = 5000, 44100
raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', SOUND, '-f', 'f32le', '-ar', str(HZ), '-'],
                     stdin=subprocess.DEVNULL, capture_output=True, check=True).stdout
x = np.frombuffer(raw, '<f4').reshape(-1, 2).astype(float)
b = np.frombuffer(open(FILE, 'rb').read(), 'u1').astype(float)
print('sound', x.shape, 'peak', np.abs(x).max().round(3), '| file', len(b), 'bytes, lasts', len(b) / 2 / RATE, 's')
loud = np.flatnonzero(np.abs(x).max(1) > 0.02)
print('noise from %.4f to %.4f s' % (loud[0] / HZ, loud[-1] / HZ))
corr = lambda a, c: float(np.corrcoef(a, c)[0, 1])

def interp(ch, t):               # mine: band-limited reading between samples (sinc, 32 samples each side)
    i = np.floor(t * HZ).astype(int); out = np.zeros(len(t))
    for k in range(-32, 33):
        d = t * HZ - (i + k)
        out += ch[np.clip(i + k, 0, len(ch) - 1)] * np.sinc(d) * np.cos(np.pi * d / 66) ** 2
    return out

want = [b[0::2] - 128, b[1::2] - 128]                 # left, right
n = len(want[0]); best = None
for start in np.arange(loud[0] / HZ - 0.02, loud[0] / HZ + 0.02, 1 / HZ):       # mine: the start is searched
    t = start + np.arange(n) / RATE
    if t[-1] * HZ > len(x) - 1: continue
    j = np.round(t * HZ).astype(int).clip(0)
    s = corr(x[j, 0], want[0]) + corr(x[j, 1], want[1])
    if best is None or s > best[0]: best = (s, start)
fine = [(corr(interp(x[:, 0], s + np.arange(n) / RATE), want[0]), s) for s in best[1] + np.arange(-20, 21) / HZ / 10]
start = max(fine)[1]
t = start + np.arange(n) / RATE
got = [interp(x[:, c], t) for c in (0, 1)]
print('first value at %.5f s' % start)
for c in (0, 1): print('likeness', 'left right'.split()[c], round(corr(got[c], want[c]), 4))
print('crossed over', round(corr(got[0], want[1]), 3), round(corr(got[1], want[0]), 3))
both, all_b = np.empty(2 * n), np.empty(2 * n)
for c in (0, 1): both[c::2], all_b[c::2] = got[c], want[c]
print('both channels', round(corr(both, all_b), 4))
print('signed instead of unsigned', round(corr(both, (all_b + 256) % 256 - 128), 3))
for r in (4950, 4975, 4990, 5010, 5025, 5050):        # mine: a wrong rate, best of nearby starts
    print('rate', r, max(round(corr(interp(x[:, 0], s + np.arange(n) / r), want[0]), 3) for s in start + np.arange(-40, 41) / HZ))
g, o = np.polyfit(both, all_b, 1)                    # heights to bytes, with the genuine file as the scale
back = np.clip(np.round(both * g + o + 128), 0, 255).astype(int)
true = (all_b + 128).astype(int)
print('gain %.1f, offset %.1f' % (g, o), '| bytes exact %.1f%%, within 8: %.1f%%, typical miss %.1f' %
      ((back == true).mean() * 100, (np.abs(back - true) <= 8).mean() * 100, np.abs(back - true).mean()))
print('last eighth of the file, likeness', round(corr(both[-n // 4:], all_b[-n // 4:]), 4))
# the same, without the genuine file: the scale 128 = full height
blind = np.clip(np.round(both * 128 + 128), 0, 255).astype(int)
print('without the file as scale: typical miss %.1f, exact %.1f%%' % (np.abs(blind - true).mean(), (blind == true).mean() * 100))
# where the file begins and ends in the sound: likeness of 100 values at a time, first and last kilobyte
for lo in list(range(0, 600, 100)) + list(range(2 * n - 600, 2 * n - 99, 100)):
    print('bytes %4d to %4d: likeness %.3f, loudest value %.3f' % (lo, lo + 99, corr(both[lo:lo + 100], all_b[lo:lo + 100]), np.abs(both[lo:lo + 100]).max()))
silent = int(np.flatnonzero(np.abs(both) > 0.05)[0])
print('bytes before the first audible value', silent, '| likeness without them', round(corr(both[silent:], all_b[silent:]), 4))
