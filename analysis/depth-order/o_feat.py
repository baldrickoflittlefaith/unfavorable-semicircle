"""C of CHECKS.txt: loudness in bands of every soundtrack.  PYTHON -B o_feat.py PART OF      writes WORK/feat/ID.npy (sides, frames, 37), half precision"""
from o_lib import *; part, of = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (0, 1); O = W/"feat"; O.mkdir(exist_ok=True); r = 8000; hop = 800; win = 1600; ED = 50*2**(np.arange(38)/6); f = np.fft.rfftfreq(4096, 1/r); wn = np.hanning(win).astype("f4"); BM = np.stack([((f >= a) & (f < b))/max(1, ((f >= a) & (f < b)).sum()) for a, b in zip(ED, ED[1:])], 1).astype("f4")
def bands(x):
    F = np.lib.stride_tricks.sliding_window_view(x, win)[::hop]; o = []
    for a in range(0, len(F), 2000): o.append(10*np.log10((np.abs(np.fft.rfft(F[a:a+2000]*wn, 4096))**2).astype("f4")@BM+1e-7))
    return np.concatenate(o) if o else np.zeros((0, 37))
if __name__ == "__main__":
    rows_ = sorted([l.rstrip("\n").split("\t") for l in open(H.parent/"depth-elsewhere/list.tsv")], key=lambda x: -float(x[3]))
    for x in rows_[part::of]:
        if (O/f"{x[0]}.npy").exists(): continue
        fn = x[4] if x[4][0] == "/" else str(P/x[4]); p = subprocess.Popen(["nice", "ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", fn, "-map", "0:a:0", "-ac", "2", "-ar", str(r), "-f", "f32le", "-"], stdout=subprocess.PIPE); tail = np.zeros((0, 2), "f4"); out = [[], []]; same = True
        while True:
            b = p.stdout.read(r*600*8)
            if len(b) < 8: break
            z = np.concatenate([tail, np.frombuffer(b[:len(b)//8*8], "<f4").reshape(-1, 2)]); n = (len(z)-win)//hop+1
            if n < 1: tail = z; continue
            same &= bool(np.abs(z[:, 0]-z[:, 1]).max() < 2e-3); tail = z[n*hop:]
            for s in (0, 1): out[s].append(bands(z[:(n-1)*hop+win, s]))
        p.wait(); 
        if out[0]: np.save(O/f"{x[0]}.npy", np.stack([np.concatenate(o) for o in (out[:1] if same else out)]).astype("f2"))
        else: print("nothing read:", x[4], flush=True)
