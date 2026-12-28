"""Check H: slide the 100 sounds over other videos, 4 kHz, 250 to 1,700 Hz, left and right one by one.
python3 -I elsewhere.py BANK.npz whole|piece SECONDS_CAP LIST.txt PART PARTS     (one path a line; a path ending in ' *' is read whole)
whole = the middle 1.8 s of each sound; piece = its loudest 0.6 s. Prints: best, best of 20 backwards sounds, top three (sound@time=score), how many of the 100 reach 0.8, channel, path"""
import sys, subprocess, numpy as np
R = 4000; b = np.load(sys.argv[1])["bank"]; cap = sys.argv[3]; BP = "highpass=f=250:p=2,highpass=f=250:p=2,lowpass=f=1700:p=2"
def down(x): return np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "s16le", "-ar", "44100", "-ac", "1", "-i", "-", "-af", BP, "-ar", str(R), "-f", "f32le", "-"], input=np.clip(x, -32768, 32767).astype(np.int16).tobytes(), capture_output=True).stdout, np.float32)
T = []
for x in b:
    x = down(x)[int(.25*R):int(2.05*R)]
    if sys.argv[2] == "piece":
        q = np.r_[0, np.cumsum(x.astype(float)**2)]; w = int(.6*R); i = (q[w:] - q[:-w]).argmax(); x = x[i:i+w]
    T.append(x)
T = np.stack(T); T = np.concatenate([T, T[:20, ::-1]]); T = T - T.mean(1, keepdims=True); T /= np.linalg.norm(T, axis=1, keepdims=True)
S = len(b); n = T.shape[1]; N = 1 << 17; F = np.conj(np.fft.rfft(T.astype(np.float32), N)).astype(np.complex64); part, parts = int(sys.argv[5]), int(sys.argv[6])
for ln, line in enumerate(open(sys.argv[4])):
    if ln % parts != part: continue
    line = line.rstrip("\n"); whole = line.endswith(" *"); path = line[:-2] if whole else line
    ch = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=channels", "-of", "csv=p=0", path], capture_output=True, text=True).stdout.strip().strip(",")
    if not ch: print(f"no sound\t\t\t\t\t{path}", flush=True); continue
    C = min(int(ch), 2)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "1", "-i", path, "-vn"] + ([] if whole else ["-t", cap]) + ["-af", BP, "-ar", str(R), "-f", "f32le", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    best = np.zeros((C, len(T))); where = np.zeros((C, len(T))); tail = np.zeros((0, C), np.float32); pos = 0; same = True
    while True:
        want = (N - len(tail)) * 4 * int(ch); d = p.stdout.read(want)
        new = np.frombuffer(d[:len(d) // (4*int(ch)) * 4 * int(ch)], np.float32).reshape(-1, int(ch))[:, :C]
        if not len(new): break
        z = np.concatenate([tail, new])
        for c in range(C):
            if c and np.abs(z[:, 0] - z[:, 1]).max() < 1e-3: best[1] = np.maximum(best[1], 0); continue
            x = z[:, c]
            if len(x) < n: continue
            m = len(x) - n + 1; X = np.fft.rfft(x, N); c2 = np.r_[0, np.cumsum(x.astype(float)**2)]; e = c2[n:n+m] - c2[:m]; loud = e > n * (3e-4)**2; e = np.sqrt(np.maximum(e, 1e-12)).astype(np.float32)
            for k in range(0, len(T), 20):
                r = np.where(loud, np.abs(np.fft.irfft(X * F[k:k+20], N)[:, :m]) / e, 0); q = r.argmax(1); v = r[np.arange(len(r)), q]; up = v > best[c, k:k+20]
                best[c, k:k+20][up] = v[up]; where[c, k:k+20][up] = (pos + q[up]) / R
        if len(new) * 4 * int(ch) < want // (4*int(ch)) * 4 * int(ch): break
        tail = z[len(z) - n + 1:]; pos += len(z) - n + 1
    p.stdout.close(); p.wait()
    for c in range(C):
        if c and best[c].max() == 0: continue
        o = np.argsort(-best[c, :S])[:3]; print("%.2f\t%.2f\t%s\t%d\t%s\t%s" % (best[c, :S].max(), best[c, S:].max(), "; ".join(f"{i+1}@{where[c, i]:.1f}s={best[c, i]:.2f}" for i in o), (best[c, :S] >= .8).sum(), "LR"[c], path), flush=True)
