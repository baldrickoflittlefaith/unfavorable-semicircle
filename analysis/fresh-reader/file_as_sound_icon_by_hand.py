"""LOCK's left channel drawn as a picture, from the words of audio-composites.md alone (before its
rewriting): 375 peaks a second, one every 128 of 48,000 samples, each peak a pixel, 256 to a row,
the result mirrored. Marked 'mine': not on the page.
Run from the project folder: python3 -B analysis/fresh-reader/file_as_sound_icon_by_hand.py OUT.png"""
import glob, subprocess, sys
import numpy as np
F = glob.glob('one-offs/first-channel/*LOCK-P5V*')[0]
raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-t', '182', '-i', F, '-vn', '-f', 'f32le', '-ar', '48000', '-'],
                     stdin=subprocess.DEVNULL, capture_output=True, check=True).stdout
x = np.frombuffer(raw, '<f4').reshape(-1, 2)[:, 0].astype(float)
def pixels(off):                                     # mine: highest value of each 128 samples from a start 'off'
    n = (len(x) - off) // 128
    return x[off:off + n * 128].reshape(n, 128).max(1)
best = max((np.corrcoef(p[:-256], p[256:])[0, 1], off) for off in range(0, 128, 8) for p in [pixels(off)])
p = pixels(best[1])
print('pixels', len(p), 'start of a pixel', best[1], 'samples')
for a, b in ((0, len(p)), (0, 180 * 375), (0, 90 * 375), (0, 45 * 375)):
    q = p[a:b]; s = {w: np.corrcoef(q[:-w], q[w:])[0, 1] for w in range(100, 400)}
    print('first %3d s: best rows' % (b // 375), [(w, round(s[w], 2)) for w in sorted(s, key=s.get)[::-1][:4]], '| 250:', round(s[250], 2), '256:', round(s[256], 2))
if len(sys.argv) > 1:
    from PIL import Image
    q = p[:len(p) // 256 * 256].reshape(-1, 256)[:, ::-1]
    lo, hi = np.percentile(q, (2, 98))
    Image.fromarray((np.clip((q - lo) / (hi - lo), 0, 1) * 255).astype('u1')).resize((768, 3 * len(q)), 0).save(sys.argv[1])
