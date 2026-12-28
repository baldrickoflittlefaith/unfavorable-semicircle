"""BRINE's hiss removed and season 15's JPEG label read, by hand, from the wiki pages alone.
Run from the project folder with a Python that has numpy."""
import glob, subprocess, numpy as np
np.seterr(all='ignore')

def sound(path, rate, start=None, length=None):
    cut = [] if start is None else ['-ss', str(start), '-t', str(length)]
    raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', *cut, '-i', path, '-vn',
                          '-ar', str(rate), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    n = int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries',
                            'stream=channels', '-of', 'csv=p=0', path], capture_output=True, text=True).stdout.strip().strip(','))
    return np.frombuffer(raw, '<f4').reshape(-1, n).astype(float)

def level(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-12)
def band(x, rate, lo, hi):
    s = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2
    f = np.fft.rfftfreq(len(x), 1 / rate)
    return 10 * np.log10(s[(f >= lo) & (f < hi)].sum() + 1e-30)

print('BRINE: right side minus left side divided by a factor, 5 seconds. A = hiss only, B = with the recording')
for n, t, what in [(2, 98, 'A'), (2, 104.7, 'B'), (0, 60, 'A'), (7, 70, 'A'), (8, 90, 'A'), (8, 98.7, 'B')]:
    for kind, path, k in [('WebM', glob.glob(f'brine/BRINE {n}-*')[0], 1.66),
                          ('MP4', glob.glob(f'archive-org/unfavorable-semicircle-archive/extracted-brine-mp4/*BRINE {n}.mp4')[0], 2 ** .75)]:
        x = sound(path, 44100, t, 5.0); l, r = x[:, 0], x[:, 1]; d = r - l / k
        print(f'  {n} at {t:5} s {what} {kind:4} factor {k:.3f} (best {(l @ l) / (l @ r):.3f}): right {level(r):6.1f} dB, left over {level(d):6.1f} dB, '
              f'lower by {level(r) - level(d):5.1f} dB; 300-800 Hz {band(r, 44100, 300, 800) - band(d, 44100, 300, 800):5.1f} dB')

print('Season 15: JPEG 1')
LABEL = [255, 218, 0, 12, 3, 1, 0, 2, 0, 3, 0, 0, 0, 16]
PAGE = [248, 200, 5, 12, 27, -10, -4, -3, 23, 23, -22, 1, 17, 1]

def five(symbol, data):
    """The five empty layers before: a table of one entry, a label, two bytes of data. TAKEN FROM the project's jpeg_labels.py,
    which leaves symbol 0 and data 127, 127. Symbol 224 and data 0, 1 are what an empty layer of 128 x 128 blocks needs."""
    out = []
    for kind, colour, first, last, bits in [(16, 1, 1, 5, 2), (17, 3, 1, 63, 1), (17, 2, 1, 63, 1), (16, 1, 6, 63, 2), (16, 1, 1, 63, 33)]:
        out += [255, 196, 0, 20, kind, 1] + [0] * 15 + [symbol, 255, 218, 0, 8, 1, colour, kind & 15, first, last, bits] + data
    return out + LABEL

def places(b, want):
    want = np.array(want, float); w = np.lib.stride_tricks.sliding_window_view(b, len(want))
    w0 = w - w.mean(1, keepdims=True); h = want - want.mean()
    return np.abs(w - want).mean(1), w0 @ h / np.sqrt((w0 ** 2).sum(1) * (h @ h))

for num in ('970558', '192733'):
    x = sound(glob.glob(f'archive-org/first-channel-clips/original/*{num}-*.mp4')[0], 44100); b = x[:, 0] * 128 + 128
    e, c = places(b, LABEL)
    print(f'  {num}: the 14 bytes alone, best places (height, mean error, likeness):', [(int(i), round(float(e[i]), 1), round(float(c[i]), 3)) for i in np.argsort(e)[:6]])
    for name, want in [('184 bytes as in jpeg_labels.py', five(0, [127, 127])), ('184 bytes, 224 and 0, 1', five(224, [0, 1]))]:
        e, c = places(b, want); c[~np.isfinite(c)] = 0; i = int(c.argmax()); far = np.r_[c[:i - 200], c[i + 200:]].max()
        print(f'   {name}: best {i}, likeness {c[i]:.3f}, elsewhere at most {far:.3f}, 34 before and after {c[i - 34]:.2f} {c[i + 34]:.2f}')
    s = i + 184; a = i + 170
    print('   label at', a, f'= {a / 44100:.4f} s:', np.round(b[a:s]).astype(int).tolist(), 'as on the page:', np.round(b[a:s]).astype(int).tolist() == PAGE)
    print('   symbol, mean of five:', round(float(np.mean([b[i + 34 * n + 21] for n in range(5)])), 1), ' the two data bytes:', [round(float(np.mean([b[i + 34 * n + k] for n in range(5)])), 1) for k in (32, 33)])
    layer = b[s:s + 6144]; bits = layer >= 128
    print('   first bits alike', {lag: round(float(np.mean(bits[:-lag] == bits[lag:])), 3) for lag in (47, 48, 49)})
    print('   first row, 48 bytes from height', s, np.round(layer[:48]).astype(int).tolist())
    print('   first bits of bytes 1, 4, 7 ... (# is 1):')
    for row in range(0, 128, 8): print(f'    {row + 1:4}', ''.join('#' if v else '.' for v in bits[row * 48:row * 48 + 48:3]))
