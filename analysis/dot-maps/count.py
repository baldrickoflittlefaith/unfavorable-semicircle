# Counts the stray dots of a 50 x 50 video at each of its 2,500 places, in stretches of 500 frames, odd and even frames apart.
# Use: python3 -B count.py VIDEO OUT.npz [most frames]
import subprocess, sys
import numpy as np
from numba import njit

@njit(cache=False)
def dots(Y, H, start, cnt, dark, med):
    lut = np.zeros(256)
    for i in range(256): lut[i] = min(255., max(0., (i - 16) * 255 / 219))
    a = np.zeros((50, 50))
    for t in range(len(Y)):
        h = np.zeros(256, np.int64); y = Y[t]
        for p in range(2500): h[y[p]] += 1
        c = 0; m = 0
        while c + h[m] < 1250: c += h[m]; m += 1
        m0 = lut[m]; med[t] = m0
        for p in range(2500): a[p // 50, p % 50] = abs(lut[y[p]] - m0)
        s = (start + t) // 500; par = (start + t) % 2
        for r in range(50):
            for c in range(50):
                v = a[r, c]
                if v <= 10: continue
                ok = True
                for i in range(max(0, r - 2), min(50, r + 3)):
                    for j in range(max(0, c - 2), min(50, c + 3)):
                        w = a[i, j]
                        if v <= .3 * w or (w > v and abs(i - r) < 2 and abs(j - c) < 2): ok = False
                if ok:
                    H[s, par, r * 50 + c] += 1; cnt[t] += 1
                    if lut[y[r * 50 + c]] < m0: dark[t] += 1

def count(video, most=1000000):
    d = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-threads', '1', '-i', video, '-an', '-fps_mode', 'passthrough', '-frames:v', str(most), '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], stdout=subprocess.PIPE)
    H = np.zeros((most // 500 + 1, 2, 2500), np.uint16); C, D, M, t = [], [], [], 0
    while True:
        b = d.stdout.read(3750 * 4000); n = len(b) // 3750
        if not n: break
        Y = np.frombuffer(b[:n * 3750], np.uint8).reshape(n, 3750)[:, :2500]
        c, k, m = np.zeros(n, np.int64), np.zeros(n, np.int64), np.zeros(n)
        dots(Y, H, t, c, k, m); C.append(c); D.append(k); M.append(m); t += n
    d.stdout.close(); d.wait()
    return H[:(t + 499) // 500], np.concatenate(C), np.concatenate(D), np.concatenate(M)

if __name__ == '__main__':
    H, c, k, m = count(sys.argv[1], int(sys.argv[3]) if len(sys.argv) > 3 else 1000000)
    np.savez_compressed(sys.argv[2], H=H, n=c.astype(np.uint8 if c.max() < 256 else np.uint16), med=m.astype(np.uint8))
    print(sys.argv[2].split('/')[-1], 'frames', len(c), 'dots a frame %.2f' % c.mean(), 'median %d' % np.median(c), 'dark %.2f' % (k.sum() / max(1, c.sum())), 'brightness 10/50/90%%: %d %d %d' % tuple(np.percentile(m, (10, 50, 90))), flush=True)
