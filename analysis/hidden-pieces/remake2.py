"""remake2.py : RETIO's copy at 0.8 of the pitch, made from the record with several piece settings (ms: piece, search, fade) and two pitches, looked for as a wave with the record itself taken out first. Comparison only."""
import sys, numpy as np; sys.path.insert(0, "."); from sounds import *; from against import look; import own, make
from scipy.signal import butter, sosfiltfilt
S = pathlib.Path(sys.argv[1]); x = np.load(S/"retio_left.npy").astype(float); r = read(S/"record/song.webm", 0, 600, 1, 44100)[0].astype("f4"); so = butter(3, [120, 1500], "band", fs=44100, output="sos"); a = sosfiltfilt(so, x)
for p in (.8, 2**(-4/12)):
    slow = own.rs(r, p)
    for seq, seek, ov in ((88, 20, 8), (50, 15, 8), (125, 25, 8), (82, 28, 12), (82, 14.68, 12), (69, 18, 8), (40, 15, 8)):
        b = sosfiltfilt(so, make.soundtouch(slow, p, seq, seek, ov).astype(float)); o = []
        for w in (.4, .15):
            n = int(w*44100); R = int(.35*44100); m = min(len(a), len(b)); c = np.arange(R+1, m-n-R-1, 11025); c, V, L, _ = look(a[:m], b[:m], c, n, R); h = np.bincount((L+R)//16, minlength=2*R//16+1); k = h.argmax(); o.append("%.2f s: %d of %d at one place (%.2f s; chance %.1f)" % (w, h[k], len(c), (k*16-R)/44100, len(c)*16/2/R))
        print("pitch x %.4f, piece %s, search %s, fade %s ms | " % (p, seq, seek, ov)+" | ".join(o), flush=True)
