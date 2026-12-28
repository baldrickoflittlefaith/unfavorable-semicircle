"""python -B measure.py LIST OUT.npz      LIST: lines "series<TAB>place<TAB>file". Every frame at stored size; background of the frame and of its quarters.
OUT: S series, N place, F file name, L frames, W width, A (all frames, 15): Y U V of the frame, then of quarters 1 to 4. Background = mean of the pixels within 6 levels of the median."""
import sys, subprocess, numpy as np, time
def bg(p):                                     # frames x pixels
    m = np.partition(p, p.shape[1] // 2, axis=1)[:, p.shape[1] // 2][:, None].astype(np.int16); k = np.abs(p - m) <= 6
    return ((p * k).sum(1) / k.sum(1)).astype(np.float32)
def read(f, n=None):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", "file:" + f, "-map", "0:v:0", *(["-frames:v", str(n)] if n else []), "-fps_mode", "passthrough", "-pix_fmt", "yuv420p", "-f", "yuv4mpegpipe", "-"], capture_output=True).stdout
    e = r.index(b"\n"); h = r[:e].split(); w, q = int(h[1][1:]), int(h[2][1:]); cw, ch = (w + 1) // 2, (q + 1) // 2; s = w * q + 2 * cw * ch + 6
    a = np.frombuffer(r, np.uint8, offset=e + 1); a = a[:len(a) // s * s].reshape(-1, s)[:, 6:]
    return a[:, :w * q].reshape(-1, q, w), a[:, w * q:w * q + cw * ch].reshape(-1, ch, cw), a[:, w * q + cw * ch:].reshape(-1, ch, cw)
def measure(f, n=None):
    P = read(f, n); o = np.zeros((len(P[0]), 15), np.float32)
    for c, x in enumerate(P):
        x = x.astype(np.int16); t, h, w = x.shape; o[:, c] = bg(x.reshape(t, -1))
        for q, (i, j) in enumerate(((0, 0), (0, 1), (1, 0), (1, 1))): o[:, 3 + 3 * q + c] = bg(x[:, i * (h // 2):(i + 1) * (h // 2), j * (w // 2):(j + 1) * (w // 2)].reshape(t, -1))
    return o, P[0].shape[2]
if __name__ == "__main__":
    S, N, F, L, W, A = [], [], [], [], [], []; t = time.time()
    for k, l in enumerate(open(sys.argv[1], encoding="utf-8")):
        s, n, f = l.rstrip("\n").split("\t")
        try: a, w = measure(f)
        except Exception as e: print("FAILED", s, n, f.split("/")[-1], repr(e)[:80], flush=True); continue
        S.append(s); N.append(int(n)); F.append(f.split("/")[-1]); L.append(len(a)); W.append(w); A.append(a)
        if k % 5000 == 4999: print(k + 1, "files", round(time.time() - t), "s", flush=True)
    np.savez(sys.argv[2], S=S, N=N, F=F, L=L, W=W, A=np.concatenate(A)); print(len(S), "files", sum(L), "frames", round(time.time() - t), "s")
