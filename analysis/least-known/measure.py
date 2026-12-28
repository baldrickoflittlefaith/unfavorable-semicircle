"""Measures the files of WINGSET, LIMIT, UPRIGHT, LANYARD and BRING again, for their five pages.
Run in the project folder:  nice PYTHON -B analysis/least-known/measure.py > analysis/least-known/measure.txt
PYTHON needs numpy; ffmpeg must be installed. One video at a time, about a minute in all."""
import subprocess, glob, numpy as np
O = 'one-offs/second-channel/'
V = [('WINGSET', O + 'WINGSET-*.webm', 16), ('LIMIT', O + 'LIMIT-*.webm', 32), ('UPRIGHT', O + '*UPRIGHT-*.webm', 50), ('LANYARD', O + '*LANYARD-*.mp4', 50), ('BRING', O + '*BRING-*.webm', 50)]
raw = lambda f, *a: subprocess.run(['ffmpeg', '-v', 'error', '-i', f, *a, '-'], capture_output=True).stdout
def frames(f, n): return np.frombuffer(raw(f, '-map', '0:v', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'rgb24'), np.uint8).reshape(-1, n, n, 3)
def sound(f, ch): return np.frombuffer(raw(f, '-map', '0:a', '-f', 'f32le'), np.float32).reshape(-1, ch)
def channels(f): return int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=channels', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.split()[0].strip(','))
if __name__ == '__main__':
    for name, pat, n in V:
        f = glob.glob(pat)[0]; p = frames(f, n).astype(np.float32); g = p.mean(3)
        d = np.abs(np.diff(p, axis=0)).mean((1, 2, 3)); print('==', name, f.split('/')[-1])
        print('picture: frames', len(p), '| same as the frame before, every value', int((d == 0).sum()), '| changed by 4 of 255 or more on average', int((d >= 4).sum()))
        print('  largest difference of red, green and blue in the average frame', round(float(np.ptp(p.mean(0), axis=2).max()), 1), '| average brightness', round(float(g.mean()), 1), '| spread inside a frame, middle', round(float(np.median(g.std((1, 2)))), 2))
        if name == 'WINGSET':
            m = g.std(0); r, c = np.unravel_index(m.argmax(), m.shape); print('  the pixel that varies most: row', r + 1, 'column', c + 1, '| pixels whose spread is over half of its', [(int(a) + 1, int(b) + 1) for a, b in zip(*np.where(m > m.max() / 2))], '| next largest spread outside its 3 x 3', round(float(np.delete(m, [(r + i) * 16 + c + j for i in (-1, 0, 1) for j in (-1, 0, 1) if 0 <= r + i < 16 and 0 <= c + j < 16]).max()), 2), 'against', round(float(m.max()), 2))
            s = np.array([int(l.split('\t')[3]) for l in open('analysis/flash-timing/wingset-changes.tsv').read().split('\n')[1:] if l]); on = s[1::2].sum()
            print('  stretches', len(s), 'sum', s.sum(), '| bright', on, 'frames =', round(100 * on / s.sum(), 1), '% | middle length', np.median(s), '| largest common divisor', np.gcd.reduce(s), '| odd lengths', int((s % 2).sum()))
        if name in ('UPRIGHT', 'LANYARD'):
            flat = g.std((1, 2)) < 15; e = np.flatnonzero(np.diff(np.r_[0, flat, 0])); fps = 30 if name == 'UPRIGHT' else 15
            print('  nearly plain stretches (spread under 15), first and last second:', [(round(a / fps, 2), round((b - 1) / fps, 2)) for a, b in zip(e[::2], e[1::2])])
            print('  place of the changes of 4 or more among the', fps, 'frames of a second:', np.bincount((np.flatnonzero(d >= 4) + 1) % fps, minlength=fps).tolist())
            print('  brightness of whole frames, lowest and highest after second 1:', round(float(g[fps:].mean((1, 2)).min()), 1), round(float(g[fps:].mean((1, 2)).max()), 1))
        if name == 'LIMIT':
            print('  pixels over 40 in the strongest colour:', int((p[0].max(2) > 40).sum()), 'rows', np.flatnonzero((p[0].max(2) > 40).any(1))[[0, -1]] + 1, 'columns', np.flatnonzero((p[0].max(2) > 40).any(0))[[0, -1]] + 1, '| brightest value', p.max())
        if name == 'BRING':
            c = p.mean((1, 2)); print('  one colour a frame: spread inside a frame', round(float(np.median(g.std((1, 2)))), 2), '| white frames (all over 240)', int((c.min(1) > 240).sum()), '| black (all under 15)', int((c.max(1) < 15).sum()), '| grey (colours within 8)', int((np.ptp(c, axis=1) < 8).sum()))
        ch = channels(f); a = sound(f, ch); on = np.abs(a).max(1) > 1e-3
        print('sound: channels', ch, '| seconds', round(len(a) / 44100, 2), '| average', a.mean(0).round(4), '| swing', a.std(0).round(3), '| at 0.99 of the limit or over', round(100 * float((np.abs(a) >= .99).mean()), 2), '%')
        x = a[:, 0] if name != 'LIMIT' else a[on].mean(1); N = 8192; k = len(x) // N; w = np.hanning(N); P = np.zeros(N // 2 + 1)
        for i in range(k): P += np.abs(np.fft.rfft(x[i * N:i * N + N] * w)) ** 2
        F = np.fft.rfftfreq(N, 1 / 44100); P[:2] = 0; q = P.cumsum() / P.sum(); print('  half of the power lies below', round(F[np.searchsorted(q, .5)]), 'Hz, 90% below', round(F[np.searchsorted(q, .9)]), '99% below', round(F[np.searchsorted(q, .99)]), '| strongest', round(F[P.argmax()]), 'Hz')
        e = 10 * np.log10((a[:len(a) // 4410 * 4410].reshape(-1, 4410 * ch) ** 2).mean(1) + 1e-14); print('  level of tenths of a second, 5% 50% 95%:', np.percentile(e, [5, 50, 95]).round(1).tolist(), 'dB')
