# Makes a video like a real one: background and brightness of a real MP4, ten new opaque dots of random color on each frame, a share of them inside a
# drawing; coded once as an upload, then twice like YouTube's copies (H.264 baseline and VP8). Counts the dots of both copies with count.py.
# All its videos are MADE BY US. Use: python3 -B make.py WORK REAL.mp4 START FRAMES DRAWING SHARE SEED CRF VP8RATE NAME   (DRAWING: a name of drawings.py, or none)
import os, subprocess, sys
import numpy as np
from numba import njit
from count import count
from drawings import drawing

@njit(cache=False)
def ground(F, G, same, last):
    b = np.zeros(25); s = np.zeros(9)
    for t in range(len(F)):
        y = F[t]
        for r in range(50):                                  # 5 x 5 median of the brightness: takes the real dots away, keeps the uneven background
            for c in range(50):
                n = 0
                for i in range(max(0, r - 2), min(50, r + 3)):
                    for j in range(max(0, c - 2), min(50, c + 3)): b[n] = y[i * 50 + j]; n += 1
                G[t, r * 50 + c] = np.sort(b[:n])[n // 2]
        for k in range(2):
            o = 2500 + 625 * k
            for r in range(25):
                for c in range(25):
                    n = 0
                    for i in range(max(0, r - 1), min(25, r + 2)):
                        for j in range(max(0, c - 1), min(25, c + 2)): s[n] = y[o + i * 25 + j]; n += 1
                    v = np.sort(s[:n])[n // 2]
                    for a in range(2):
                        for d in range(2): G[t, 2500 * (k + 1) + (2 * r + a) * 50 + 2 * c + d] = v
        m = 0
        for p in range(2500): m = max(m, abs(int(y[p]) - int(last[p])))
        same[t] = m <= 6                                     # the real video repeats this frame, so the made one does too
        last[:] = y[:2500]

def pipe(args): return subprocess.Popen(['nice', '-n', '10'] + args.split(), stdin=subprocess.PIPE)

def size(f):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'packet=size', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.split()
    return np.mean([int(x.strip(',')) for x in o])

def make(W, real, start, N, name, q, seed, crf, rate, out):
    r = np.random.default_rng(seed); on = np.flatnonzero(drawing(name)) if name != 'none' else np.arange(2500)
    base = W + '/' + out; X = 'ffmpeg -nostdin -y -v error -f rawvideo -pix_fmt yuv444p -s 50x50 -r 30 -i pipe:0 '
    e = pipe(X + '-c:v libx264 -threads 1 -preset fast -crf 18 -pix_fmt yuv420p ' + base + '-up.mkv')
    d = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-threads', '1', '-i', real, '-an', '-fps_mode', 'passthrough', '-vf', 'select=gte(n\\,%d)' % start, '-frames:v', str(N), '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], stdout=subprocess.PIPE)
    last = np.zeros(2500, np.uint8); P = V = None; T = 0
    while True:
        b = d.stdout.read(3750 * 2000); n = len(b) // 3750
        if not n: break
        F = np.frombuffer(b[:n * 3750], np.uint8).reshape(n, 3750); G = np.zeros((n, 7500), np.uint8); same = np.zeros(n, np.bool_); ground(F, G, same, last)
        pl = np.where(r.random((n, 10)) < q, on[r.integers(0, len(on), (n, 10))], r.integers(0, 2500, (n, 10))); c = r.integers(0, 256, (n, 10, 3)).astype(float)
        yuv = np.stack([16 + .257 * c[..., 0] + .504 * c[..., 1] + .098 * c[..., 2], 128 - .148 * c[..., 0] - .291 * c[..., 1] + .439 * c[..., 2], 128 + .439 * c[..., 0] - .368 * c[..., 1] - .071 * c[..., 2]], -1).round().astype(np.uint8)
        if P is not None and same[0]: pl[0], yuv[0] = P, V
        for t in np.flatnonzero(same[1:]) + 1: pl[t], yuv[t] = pl[t - 1], yuv[t - 1]
        P, V = pl[-1].copy(), yuv[-1].copy()
        for k in range(3): G[np.arange(n)[:, None], pl + 2500 * k] = yuv[..., k]
        e.stdin.write(G.tobytes()); T += n
    e.stdin.close(); e.wait(); d.stdout.close(); d.wait()
    subprocess.run(('nice -n 10 ffmpeg -nostdin -y -v error -i %s-up.mkv -c:v libx264 -threads 1 -profile:v baseline -preset medium -crf %s %s.mp4' % (base, crf, base)).split(), check=True)
    subprocess.run(('nice -n 10 ffmpeg -nostdin -y -v error -i %s-up.mkv -c:v libvpx -threads 1 -b:v %s -g 128 -deadline good -cpu-used 1 %s.webm' % (base, rate, base)).split(), check=True)
    res = []
    for x in ('mp4', 'webm'):
        H, c, k, m = count(base + '.' + x); np.savez_compressed('%s-%s.npz' % (base, x), H=H, n=c, med=m.astype(np.uint8)); res += [size(base + '.' + x), c.mean(), k.sum() / max(1, c.sum())]
        os.remove(base + '.' + x)
    os.remove(base + '-up.mkv'); return T, res

if __name__ == '__main__':
    W, real, start, N, name, q, seed, crf, rate, out = sys.argv[1:]
    T, a = make(W, real, int(start), int(N), name, float(q), int(seed), crf, rate, out)
    print('%s MADE frames %d drawing %s share %s | MP4 bytes %.0f dots %.2f dark %.2f | WebM bytes %.0f dots %.2f dark %.2f' % (out, T, name, q, *a), flush=True)
