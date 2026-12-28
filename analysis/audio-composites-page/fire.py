"""The worked example of wiki/pages/sound/audio-composites.md: the file Blueprint_Effect_Fire.uasset in the sound of 917263.
Reads the values, compares them with the file, follows one name byte by byte, repeats the slowing and the compression
with a copy made by this project, and draws fire-word.png and fire-bytes.png.
Run from the project folder: python3 -B analysis/audio-composites-page/fire.py   (numpy, matplotlib, pillow, ffmpeg with libsoxr)"""
import glob, os, subprocess, sys, tempfile
import numpy as np
sys.path.insert(0, 'analysis/shorter-pages'); import kit
O = 'analysis/audio-composites-page/'; RATE, HZ = 5000, 44100
SOUND = glob.glob('archive-org/first-channel-clips/original/*917263*')[0]
B = np.frombuffer(open('analysis/season15/ue4/genuine/Blueprint_Effect_Fire.uasset', 'rb').read(), 'u1').astype(int)
def ff(*a, data=None):
    return subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', *a], input=data, stdin=None if data else subprocess.DEVNULL, capture_output=True, check=True).stdout
def decode(p): return np.frombuffer(ff('-i', p, '-f', 'f32le', '-ar', str(HZ), '-'), '<f4').reshape(-1, 2).astype(float)
def at(ch, t):                                       # height between two samples: windowed sinc, 32 samples to each side
    i = np.floor(t * HZ).astype(int); out = np.zeros(len(t))
    for k in range(-32, 33):
        d = t * HZ - (i + k); out += ch[np.clip(i + k, 0, len(ch) - 1)] * np.sinc(d) * np.cos(np.pi * d / 66) ** 2
    return out
n = len(B) // 2
def read(x, starts):                                 # both channels, 5,000 values a second, joined left, right, left ...
    best = max((np.corrcoef(at(x[:, 0], s + np.arange(n) / RATE), B[0::2])[0, 1], s) for s in starts)[1]
    out = np.empty(2 * n)
    for c in (0, 1): out[c::2] = at(x[:, c], best + np.arange(n) / RATE)
    return out, best
def report(name, h):
    w = h[48:]; b = B[48:2 * n]; g, o = np.polyfit(w, b, 1); r = np.clip(np.round(w * g + o), 0, 255); e = np.abs(r - b)
    print('%-44s likeness %.4f | exact %4.1f%%, within 8 %4.1f%%, within 20 %4.1f%% | mean miss %.1f, root mean square %.1f' %
          (name, np.corrcoef(w, b)[0, 1], (e == 0).mean() * 100, (e <= 8).mean() * 100, (e <= 20).mean() * 100, e.mean(), np.sqrt((e ** 2).mean())))
    return g, o
x = decode(SOUND); coarse = np.arange(.030, .034, 1 / HZ)
h, s = read(x, coarse); h, s = read(x, s + np.arange(-10, 11) / HZ / 10)
print('first value at %.5f s; bytes 0 to 47 at most %.3f high, then %.3f' % (s, np.abs(h[:47]).max(), np.abs(h[48:60]).max()))
g, o = report('the video, without the first 48 bytes', h)
print('byte = %.1f x height + %.1f' % (g, o))
z = B[48:2 * n]; r = np.clip(np.round(h[48:] * g + o), 0, 255); print('zeros in the file %.1f%%; exact among zeros %.1f%%, among the others %.1f%%' % ((z == 0).mean() * 100, (r == z)[z == 0].mean() * 100, (r == z)[z > 0].mean() * 100))
# the same file, slowed and compressed here
with tempfile.TemporaryDirectory() as T:
    w = T + '/slow.wav'; ff('-f', 'u8', '-ar', '5000', '-ch_layout', 'stereo', '-i', 'analysis/season15/ue4/genuine/Blueprint_Effect_Fire.uasset', '-af', 'aresample=44100:resampler=soxr:precision=28', '-c:a', 'pcm_f32le', w)
    near = np.arange(-.0005, .0005, .1 / HZ); report('made here: slowed with libsoxr', read(decode(w), near)[0])
    wi = T + '/s16.wav'; ff('-i', w, '-c:a', 'pcm_s16le', wi)
    for k in ('256k', '128k', '64k'):
        m = T + '/a.m4a'; ff('-y', '-i', wi, '-c:a', 'aac', '-b:a', k, m); report('made here: slowed, then AAC at %sbit/s' % k, read(decode(m), near)[0])
    f = T + '/fast.wav'                              # not slowed: one byte a sample, 44,100 a second in each channel
    ff('-f', 'u8', '-ar', '44100', '-ch_layout', 'stereo', '-i', 'analysis/season15/ue4/genuine/Blueprint_Effect_Fire.uasset', '-c:a', 'pcm_s16le', f)
    m = T + '/b.m4a'; ff('-y', '-i', f, '-c:a', 'aac', '-b:a', '128k', m); q = decode(m)
    z = max((np.corrcoef(q[d:d + n, :].ravel(), B[:len(q[d:d + n]) * 2])[0, 1], d) for d in range(0, 40)); print('made here: not slowed, AAC at 128kbit/s: likeness %.4f' % z[0])
# one name, byte by byte
WORD = b'Blueprint_Effect_Fire'; raw = bytes(B.astype('u1')); places = [i for i in range(len(raw)) if raw.startswith(WORD, i)]
print('the name stands', len(places), 'times, at bytes', places)
sc = [(np.abs(h[i:i + 21] * g + o - B[i:i + 21]).mean().round(1), i) for i in places]; print('mean miss at each', sc)
P = 593; print('byte | sign | channel | time | height expected | height heard | byte read')
for i in range(P - 4, P + 21):
    print(i, B[i], chr(B[i]) if i >= P else '.', 'LR'[i % 2], '%.5f' % (s + i // 2 / RATE), '%.2f' % ((B[i] - 128) / 128), '%.2f' % h[i], int(round(h[i] * g + o)), int(round(h[i] * 128 + 128)))
rng = np.random.default_rng(1); v = h[P:P + 21]; q = np.corrcoef(v, B[P:P + 21])[0, 1]
print('likeness of the name %.3f; best of 100,000 other orders of its letters %.3f' % (q, max(np.corrcoef(v, rng.permutation(B[P:P + 21]))[0, 1] for _ in range(100000))))
# drawing 1: the name
im, d = kit.sheet(620); X = lambda i: 62 + (i - P) * 44
for c, (y0, name, col) in enumerate(((60, 'Left channel', kit.BLUE), (310, 'Right channel', kit.ORANGE))):
    Y = lambda v: y0 - v * 200
    d.line([14, Y(0), 986, Y(0)], fill='#555555', width=2)
    t = s + (np.arange(P - 1.4, P + 22, .05) - c) / 2 / RATE
    d.line([(X((tt - s) * 2 * RATE + c), Y(max(v, -.86))) for tt, v in zip(t, at(x[:, c], t))], fill='#bdbdbd', width=4)
    kit.words(d, 330 if c else 300, Y(-.78), name, col, 38)
    for i in range(P, P + 21):
        if i % 2 == c: kit.ring(d, X(i), Y((B[i] - 128) / 128), 13, col, 5); d.ellipse([X(i) - 6, Y(h[i]) - 6, X(i) + 6, Y(h[i]) + 6], fill='#ffffff')
for i in range(P, P + 21): d.text((X(i), 590), chr(B[i]), font=kit.font(48), fill=kit.ORANGE if i % 2 else kit.BLUE, anchor='ms')
im.save(O + 'fire-word.png', optimize=True)
# drawing 2: file and reading, one byte a square
R = 98; rows = 2 * n // R; im, d = kit.sheet(70 + rows * 5 + 14)
for k, (name, v) in enumerate((('The genuine file', B[:2 * n]), ('Read from the video', np.clip(h * g + o, 0, 255)))):
    kit.words(d, 10 + k * 500, 48, name, kit.INK, 38); kit.put(im, v[:rows * R].reshape(rows, R), 5 + k * 500, 66, 490, rows * 5)
d.rectangle([505, 66, 505 + 48 * 5, 71], outline=kit.ORANGE, width=3)
im.save(O + 'fire-bytes.png', optimize=True); print('rows', rows)
