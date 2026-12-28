"""Draws the pictures and cuts the clips of the pages WINGSET, LIMIT, UPRIGHT, LANYARD and BRING.
Run in the project folder with a Python that has numpy, scipy and matplotlib: nice PYTHON -B analysis/least-known/figures.py [names]"""
import sys; sys.path[:0] = ['analysis/least-known', 'analysis/shorter-pages']
from measure import *; from kit import *; from matplotlib import colormaps
O, O2 = 'one-offs/second-channel/', 'analysis/least-known/'; fs = 44100; want = sys.argv[1:]
def out(im, n):
    if '-sound' in n: im = im.convert('P', palette=Image.ADAPTIVE, colors=128)
    im.save(O2 + n, optimize=True); print(n, im.size)
one = lambda pat: sorted(glob.glob(O + pat))[-1]
def clip(f, t, s, gain, n):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-t', str(s), '-i', f, '-map', '0:a', '-af', f'volume={gain},afade=t=in:d=0.05,afade=t=out:st={s - .1}:d=0.1', '-ac', '1', '-b:a', '96k', '-map_metadata', '-1', O2 + n]); print(n)
def spectro(x, t0, fmax, n, title, step, fstep, size=2048, rng=50, notes=(), base=None):
    """x = one channel; the colour runs over rng dB below the loudest thousandth"""
    W, H, L, T = 850, 380, 130, 60; hop = (len(x) - size) / (W - 1); w = np.hanning(size)
    S = np.array([np.abs(np.fft.rfft(x[int(i * hop):int(i * hop) + size] * w)) for i in range(W)]).T[:int(fmax / fs * size) + 1]
    S = 20 * np.log10(S + 1e-6); S = ((S - np.percentile(S, 99.8) + rng) / rng).clip(0, 1)[::-1]
    im, d = sheet(T + H + 110); im.paste(Image.fromarray((colormaps['inferno'](S)[..., :3] * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR, box=(0, .5, W, len(S) - .5)), (L, T))
    words(d, L, 44, title, n=34); sec = len(x) / fs
    for f in range(0, int(fmax) + 1, fstep): y = T + H - f / fmax * H; d.line([L - 10, y, L, y], fill=DIM, width=3); d.text((L - 16, y), f'{f:,}', font=font(34), fill=DIM, anchor='rm')
    for i in range(int(sec / step) + 1):
        t = t0 + i * step; xx = L + i * step / sec * W; d.line([xx, T + H, xx, T + H + 10], fill=DIM, width=3)
        if xx < 960: d.text((xx, T + H + 14), f'{int(t // 60)}:{int(t % 60):02d}', font=font(34), fill=DIM, anchor='ma')
    d.text((L + W, T + H + 60), 'Pitch in Hz, left. Bright = loud', font=font(34), fill=DIM, anchor='ra')
    for t, f, s in notes: words(d, L + (t - t0) / sec * W, T + H - f / fmax * H, s, n=34, a='mm')
    out(im, n)
if not want or 'wingset' in want:
    p = frames(one('WINGSET-*'), 16); im, d = sheet(1000)
    for x, k, s in ((0, 20, 'Dim'), (510, 60, 'Bright')):
        put(im, p[k], x, 50, 480, 480); words(d, x, 38, s); d.rectangle([x + 3 * 30 - 4, 50 + 9 * 30 - 4, x + 6 * 30 + 4, 50 + 13 * 30 + 4], outline=ORANGE, width=5)
    s = [l.split('\t') for l in open('analysis/flash-timing/wingset-changes.tsv').read().split('\n')[1:] if l]; b = np.zeros(4500); b[4281:] = -1
    for l in s: b[int(l[2]):int(l[2]) + int(l[3])] = l[1] == 'bright'
    words(d, 0, 590, 'The square over time: orange = bright, gray = dim', n=34)
    for r in range(5):
        y = 620 + r * 74; words(d, 0, y + 44, f'{r // 2}:{r % 2 * 30:02d}', DIM, 34); q = b[r * 900:r * 900 + 900]
        for i in range(900):
            if q[i] >= 0: d.line([90 + i, y, 90 + i, y + 56], fill=ORANGE if q[i] else '#4a4a48')
    out(im, 'wingset.png'); f = one('WINGSET-*'); x = sound(f, 1)[:, 0]
    spectro(x[44 * fs:64 * fs], 44, 1500, 'wingset-sound.png', 'WINGSET, 0:44 to 1:04', 4, 500); clip(f, 44, 20, .4, 'wingset.mp3')
if not want or 'limit' in want:
    p = frames(one('LIMIT-*webm'), 32)[0].astype(float); im, d = sheet(560); put(im, p, 0, 60, 480, 480); q = p[7:22, 7:22]; put(im, q * 255 / q.max(), 510, 60, 480, 480)
    words(d, 0, 44, 'The whole frame'); words(d, 510, 44, 'The middle, brightened'); d.rectangle([7 * 15, 60 + 7 * 15, 22 * 15, 60 + 22 * 15], outline=ORANGE, width=4); d.rectangle([0, 60, 479, 539], outline='#4a4a48', width=2); out(im, 'limit.png')
    a = sound(one('LIMIT-*webm'), 2); spectro(a[int(774 * fs):int(791 * fs), 0], 774, 5000, 'limit-sound.png', 'LIMIT, sound 1, left channel', 4, 1000, rng=60); spectro(a[int(2657 * fs):int(2687 * fs), 1], 2657, 2000, 'limit-sound-16.png', 'LIMIT, sound 16, right channel', 10, 500, 4096, 60); clip(one('LIMIT-*webm'), 2657, 20, 4, 'limit-16.mp3')
if not want or 'upright' in want:
    p = frames(one('*UPRIGHT-*'), 50); im, d = sheet(800)
    for i, k in enumerate((0, 131, 132, 156, 164, 165)): x, y = i % 3 * 340, 50 + i // 3 * 400; put(im, p[k], x, y, 320, 320); words(d, x, y - 10, f'{k / 30:.2f} s')
    out(im.crop((0, 0, 1000, 790)), 'upright.png'); f = one('*UPRIGHT-*'); x = sound(f, 2)[:, 0]; spectro(x, 0, 3000, 'upright-sound.png', 'UPRIGHT, whole', 3, 1000); clip(f, 0, 12.07, .2, 'upright.mp3')
if not want or 'lanyard' in want:
    p = frames(one('*LANYARD-*'), 50); im, d = sheet(800)
    for i, k in enumerate((13, 14, 70, 200, 320, 449)): x, y = i % 3 * 340, 50 + i // 3 * 400; put(im, p[k], x, y, 320, 320); d.rectangle([x, y, x + 319, y + 319], outline='#4a4a48'); words(d, x, y - 10, f'{k / 15:.2f} s')
    out(im.crop((0, 0, 1000, 790)), 'lanyard.png'); f = one('*LANYARD-*'); x = sound(f, 1)[:, 0]; spectro(x[10 * fs:20 * fs], 10, 5000, 'lanyard-sound.png', 'LANYARD, 0:10 to 0:20', 2, 1000); clip(f, 10, 20, .6, 'lanyard.mp3')
if not want or 'bring' in want:
    c = np.fromfile('viewer/composites/one-offs/bring.rgb', np.uint8).reshape(-1, 3).astype(float); a = np.zeros((147 * 147, 3)); m = np.zeros(147 * 147); a[0::2] = c[:10805]; m[0::2] = 1; a = a.reshape(147, 147, 3); m = m.reshape(147, 147)
    A = np.pad(a, ((1, 1), (1, 1), (0, 0))); M = np.pad(m, 1); nb = lambda z: z[:-2, 1:-1] + z[2:, 1:-1] + z[1:-1, :-2] + z[1:-1, 2:]
    full = np.where(m[..., None] > 0, a, nb(A) / nb(M)[..., None].clip(1)); im, d = sheet(560)
    put(im, full, 0, 60, 490, 490); s = mean(full, 1.6); put(im, (s - s.min()) * 255 / np.ptp(s), 508, 60, 490, 490, True); words(d, 0, 44, 'At 147 × 147'); words(d, 508, 44, 'Smoothed by this project', n=34); out(im, 'bring.png')
    f = one('*BRING-*webm'); x = sound(f, 1)[:, 0]; spectro(x[8 * fs:24 * fs], 8, 2000, 'bring-sound.png', 'BRING, 0:08 to 0:24', 4, 500, 4096); clip(f, 8, 16, .12, 'bring.mp3'); clip(f, 160, 10, .12, 'bring-middle.mp3')
    n = fs // 10; l = np.abs(x[:len(x) // fs * fs].reshape(-1, fs)); g = (l >= .99).mean(1); im, d = sheet(400); words(d, 0, 40, 'Share of each second at the limit', n=34)
    for i, v in enumerate(g): d.line([90 + i * 2.4, 320, 90 + i * 2.4, 320 - 250 * v], fill=ORANGE if 83 <= i < 257 else BLUE, width=3)
    for v, s in ((0, '0'), (1, '100%')): d.text((84, 320 - 250 * v), s, font=font(30), fill=DIM, anchor='rm')
    for i in range(0, 361, 60): d.text((90 + i * 2.4, 332), f'{i // 60}:00', font=font(34), fill=DIM, anchor='ma')
    out(im, 'bring-limit.png')
if not want or 'delock' in want:   # the three panels of analysis/families/lock-links/upright-delock.png, relabelled on black
    z = Image.open('analysis/families/lock-links/upright-delock.png').convert('RGB'); a = np.asarray(z).astype(int); w = (a.min(2) > 235)
    c = np.flatnonzero(w[int(len(w) * .15):int(len(w) * .95)].mean(0) < .97); r = np.flatnonzero(w[:, c].mean(1) < .75); r = r[r > len(w) * .08]
    g = np.split(c, np.flatnonzero(np.diff(c) > 3) + 1); g = [q for q in g if len(q) > 100]; print('panels', [(q[0], q[-1]) for q in g], 'rows', r[0], r[-1]); assert len(g) == 3
    im, d = sheet(385)
    for i, (q, s) in enumerate(zip(g, ('DELOCK', 'Repeated as a tile', 'UPRIGHT'))): im.paste(z.crop((q[0], r[0], q[-1] + 1, r[-1] + 1)).resize((325, 325), Image.LANCZOS), (i * 337, 60)); words(d, i * 337, 44, s, n=34)
    out(im, 'upright-delock.png')
