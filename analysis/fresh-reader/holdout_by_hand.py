"""Reads two words of HOLDOUT with the steps printed on the wiki page, not with
the project's programs. Usage, from the project folder:
python3 analysis/fresh-reader/holdout_by_hand.py [WORD ...]"""
import re, subprocess, sys
import numpy as np
SR = 44100
PIECE = 44106.129              # page: samples in a piece
raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i',
    'one-offs/second-channel/HOLDOUT.webm', '-vn', '-t', '1200', '-ar', str(SR),
    '-f', 'f32le', '-'], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.float32)
start = int(np.argmax(np.abs(x) > 0.2))
print('first sample above 0.2:', start, 'of', len(x), 'peak', np.abs(x).max())
page = open('wiki/pages/second-channel/holdout.md').read()
marked = page.split('```\n0:00  ')[1].split('\n```')[0]
KEY = 'By the swing of the square manthe tide of the seawaterseeps beneath the hidden rockIn the murkiness '
assert len(KEY) == 100
heard = re.sub(r'\n\n[\d:]+  ', '', marked)
heard = re.sub(r'\[.\]', '', heard).replace(' >> ', '').replace('\n', '')
def piece(n, lo=.05, hi=.95):
    s = start + (n - 1) * PIECE
    return x[int(round(s + lo * SR)):int(round(s + hi * SR))]
def like(a, b, move=80):
    """best correlation, one wave moved by up to `move` samples"""
    m = a[move:-move] - a[move:-move].mean(); best = -1
    n = len(m) + 2 * move
    size = 1 << (n + len(m)).bit_length()
    c = np.fft.irfft(np.fft.rfft(b[:n], size) * np.conj(np.fft.rfft(m, size)), size)[:2 * move + 1]
    k = np.cumsum(np.r_[0, b.astype(float)]); q = np.cumsum(np.r_[0, b.astype(float) ** 2])
    L = len(m); i = np.arange(2 * move + 1)
    sd = np.sqrt(q[i + L] - q[i] - (k[i + L] - k[i]) ** 2 / L)
    return float((c / (sd * np.linalg.norm(m))).max())
examples = {}
for i, c in enumerate(KEY):
    examples.setdefault(c, i + 1)
print(len(examples), 'characters in the key')
print('pieces 6/19, 6/26, 19/26:', *(round(like(piece(a), piece(b)), 3) for a, b in ((6, 19), (6, 26), (19, 26))))
print('piece 6 to the other 27 of the first 30, highest:', round(max(like(piece(6), piece(n)) for n in range(1, 31) if n not in (6, 19, 26)), 3))
def read(first, last):
    out = ''
    for n in range(first, last + 1):
        r = sorted(((like(piece(n), piece(p)), c, p) for c, p in examples.items()), reverse=True)
        t = start / SR + (n - 1) * PIECE / SR
        print(f'  piece {n} at {int(t)//60}:{t%60:05.2f}  {r[0][1]!r} {r[0][0]:.3f} (piece {r[0][2]})   next {r[1][1]!r} {r[1][0]:.3f}')
        out += r[0][1] if r[0][0] > .8 else '?'
    print(' ', repr(out))
for word in sys.argv[1:] or ['orange', 'wishes', 'bureaucracy']:
    n = heard.index(word) + 1
    print(word, 'by counting: piece', n)
    read(n, n + len(word) - 1)
