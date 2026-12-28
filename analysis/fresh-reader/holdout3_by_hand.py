"""A fresh reading of the noise of HOLDOUT, written from the words of the wiki's page alone
(version of the morning of 25 December 2026), before any script of the project was opened.

    python3 -B holdout3_by_hand.py VIDEO [PAGE.md] [--plain] [--shift=N]

Input:  the video's file; the page, only to score the result against its uncorrected text.
Taken from the page: sound at 11,025 samples a second from the beginning of the file; piece n
begins (n - 1) x 1.000139 s after the start; the middle 0.9 s of each piece; a shift of up to 20
samples either way; under 0.8 to every example = a new noise; the key of 100 characters; the ten
phrases by the piece in which each noise comes first.
The cut begins at the first sample above 0.2 of full height, which is sample 0 in HOLDOUT.
--plain uses only what stood outside the folds: 1.000139 s, no shift, no key phrases.
--shift=N allows N samples in place of 20.
"""
import re, subprocess, sys
import numpy as np

args = [a for a in sys.argv[1:] if not a.startswith('--')]
plain = '--plain' in sys.argv
RATE, STEP, N = 11025, (1.000139 if plain else 44106.129 / 44100), 5495
SHIFT = 0 if plain else next((int(a[8:]) for a in sys.argv if a.startswith('--shift=')), 20)
LONG, EDGE = int(.9 * RATE), int(.05 * RATE)
KEY = ('By the swing of the square manthe tide of the seaw'
       'aterseeps beneath the hidden rockIn the murkiness ')
PHRASES = {116: 'l', 128: 'v', 130: 'V', 194: 'A', 234: 'T', 289: 'z', 317: 'W', 351: 'S', 458: 'H', 808: 'F'}

raw = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-i', args[0], '-vn', '-ar', str(RATE),
                        '-f', 'f32le', '-'], stdin=subprocess.DEVNULL, stdout=subprocess.PIPE)
sound = np.frombuffer(raw.stdout.read(), np.float32)
loud = np.flatnonzero(np.abs(sound) > .2)
print(f'samples {len(sound)}, first and last above 0.2: {loud[0]}, {loud[-1]}, '
      f'so {(loud[-1] - loud[0] + 1) / RATE / STEP:.3f} pieces')

SIZE = 2 ** 14
def piece(n):                                   # where the middle of piece n begins; n from 1
    return loud[0] + round((n - 1) * STEP * RATE) + EDGE
def unit(x):
    x = x - x.mean()
    return x / np.linalg.norm(x)

examples, first = [], []                        # spectra of one example of each noise
kind = np.zeros(N, int); best = np.zeros(N); second = np.zeros(N)
for n in range(1, N + 1):
    a = piece(n)
    wide = sound[a - SHIFT:a + LONG + SHIFT].astype(float)
    # likeness at every shift: normalised by the energy of the window at that shift
    c1, c2 = np.cumsum(np.r_[0, wide]), np.cumsum(np.r_[0, wide ** 2])
    m = c1[LONG:] - c1[:-LONG]; e = np.sqrt(c2[LONG:] - c2[:-LONG] - m ** 2 / LONG)
    W = np.fft.rfft(wide, SIZE)
    s = [float((np.fft.irfft(W * np.conj(E), SIZE)[:len(e)] / e).max()) for E in examples]
    if not s or max(s) < .8:
        examples.append(np.fft.rfft(unit(sound[a:a + LONG].astype(float)), SIZE)); first.append(n)
        kind[n - 1] = len(examples) - 1; best[n - 1] = 1; second[n - 1] = max(s, default=0)
    else:
        o = np.argsort(s)[::-1]; kind[n - 1] = o[0]; best[n - 1] = s[o[0]]
        second[n - 1] = s[o[1]] if len(o) > 1 else 0
print(f'different noises {len(examples)}; lowest likeness to own noise {best.min():.3f}, '
      f'highest to another met before {second.max():.3f}')

letter, clash = {}, 0
for i, c in enumerate(KEY):
    if letter.setdefault(kind[i], c) != c: clash += 1
from_key = ''.join(letter.get(k, '?') for k in kind)
print(f'key: {len(letter)} noises, contradictions {clash}; read with it alone {N - from_key.count("?")} of {N}')
if not plain:
    for p, c in PHRASES.items():
        if first[kind[p - 1]] != p: print('piece', p, 'is not the first of its noise')
        letter[kind[p - 1]] = c
text = ''.join(letter.get(k, '?') for k in kind)
print('pieces 734 to 744:', text[733:744], '| likeness of 734 to 61:', kind[733] == kind[60])
print('first 240:', text[:240])

if len(args) > 1:                               # the page's own text, its marks removed
    page = open(args[1], encoding='utf-8').read()
    block = page.split('```\n')[1] if '0:00  By' in page else ''
    block = re.sub(r'(?m)^\d+:\d\d(:\d\d)?  ', '', block)
    block = re.sub(r'\[.\]', '', block).replace(' >> ', '').replace('\n', '')
    same = sum(a == b for a, b in zip(text, block))
    print(f'page: {len(block)} characters; the same {same} of {N}')
    for i, (a, b) in enumerate(zip(text, block)):
        if a != b: print('first difference at', i + 1, repr(text[i-20:i+20]), repr(block[i-20:i+20])); break

# breaks, from the reading alone: a turn is 708 characters; compare each place with 708 minus the losses
if not plain:
    turns, at = [], 0
    # one whole turn, put together by following the text: every run of 24 characters names its successors
    from collections import Counter, defaultdict
    after = defaultdict(Counter)
    for i in range(N - 24): after[text[i:i + 24]][text[i + 24]] += 1
    t = text[:24]
    while len(t) < 2000 and after[t[-24:]]:
        t += after[t[-24:]].most_common(1)[0][0]
    period = next((p for p in range(300, 1200) if t[p:p + 200] == t[:200]), None)
    print('one turn, by the most frequent continuation:', period, 'characters')
    print(t[:period or 0])
    turn = t[:period] if period else ''
    if turn:
        P, breaks = len(turn), []
        where = 0
        for i, c in enumerate(text):
            if c == turn[where % P]:
                where += 1; continue
            # a break: the next place that agrees over 40 characters, the nearest forward one
            for d in range(1, P):
                w = where + d
                tail = text[i:i + 40]
                if all(tail[k] == turn[(w + k) % P] for k in range(len(tail))): break
            breaks.append((i + 1, d)); where = w + 1
        print('breaks (first piece after the break, characters skipped):', breaks, len(breaks))
        edge = [1] + [b for b, _ in breaks] + [N + 1]
        length = np.diff(edge)
        print('blocks:', len(length), 'of', length.min(), 'to', length.max(), 'pieces:', length.tolist())
        # order: block B follows A when A's end, one lost character and B's beginning join in the turn
        start, w = [], 0
        for k, L in enumerate(length):
            start.append(w % P); w += L + (breaks[k][1] if k < len(breaks) else 0)
        after = {k: [j for j in range(len(length)) if start[j] == (start[k] + length[k] + 1) % P]
                 for k in range(len(length))}
        print('possible successors of each block:', after)
        k = 0; order = [0]
        while after[k] and after[k][0] not in order: k = after[k][0]; order.append(k)
        number = {b: n for n, b in enumerate(order)}
        print('numbers of the blocks in the order played:', [number.get(k) for k in range(len(length))])
        names = sorted(str(k) for k in range(len(length)))
        print('names sorted as text:                     ', [int(x) for x in names])
