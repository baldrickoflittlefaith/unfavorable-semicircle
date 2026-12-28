"""Take the hiss out of BRINE's right side with the left.  python -B clean_brine.py OUTDIR FILE...   writes OUTDIR/NAME.npy (22,050 Hz, right minus what the left predicts, and the same for left)"""
import sys, pathlib, subprocess, numpy as np
R = 22050; N = 4096; H = 1024; w = np.hanning(N + 1)[:-1]
def st(x): x = np.pad(x, N); return np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x, N)[::H] * w, axis=1)
def ist(X, n):
    o = np.zeros(len(X)*H + N); q = np.fft.irfft(X, N, axis=1) * w
    for i, a in enumerate(q): o[i*H:i*H+N] += a
    return (o / 1.5)[N:N+n]
def rest(A, B):
    """B minus its best prediction from A, per frequency; frames with the largest misfit are left out and the fit repeated"""
    g = (A.conj()*B).sum(0) / (np.abs(A)**2).sum(0)
    for _ in range(6):
        e = np.abs(B - g*A)**2; k = e <= np.quantile(e, .7, axis=0); g = (A.conj()*B*k).sum(0) / ((np.abs(A)**2*k).sum(0) + 1e-12)
    return B - g*A, g
if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1]); out.mkdir(exist_ok=True, parents=True)
    for f in sys.argv[2:]:
        x = np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-threads","1","-i",f,"-map","0:a:0","-ac","2","-ar",str(R),"-f","f32le","-"],capture_output=True).stdout, np.float32).reshape(-1, 2).T.astype(float)
        A, B = st(x[0]), st(x[1]); e, g = rest(A, B); y = ist(e, x.shape[1]); np.save(out/(pathlib.Path(f).stem + ".npy"), y.astype(np.float32))
        b = slice(int(250*N/R), int(1700*N/R)); m = np.median(np.abs(e[:, b])**2, 0).sum() / np.median(np.abs(B[:, b])**2, 0).sum()
        print(pathlib.Path(f).stem, "hiss left, 250 to 1,700 Hz: %.1f dB" % (10*np.log10(m)), "| right over left at 300, 500, 1000, 1500 Hz:", [f"{abs(g[int(h*N/R)]):.2f}" for h in (300, 500, 1000, 1500)], flush=True)
