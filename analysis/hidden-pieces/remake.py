"""remake.py SOUND SIDE RECORD factor ... : the record put through our copy of SoundTouch (Audacity's settings) with the pitch changed by each factor, length kept, then looked for as a WAVE in the soundtrack (comparison only). Windows of 0.4 s, 2 a second, best place within 0.4 s of the same moment. If the same program made a copy from the same upload, the best places gather at one distance."""
import sys, numpy as np; from sounds import *; from follow import find; from against import look; import own
from scipy.signal import butter, sosfiltfilt
f, ch, sr, _ = find(sys.argv[1]); x = read(f, 0, 600, ch, 44100)[int(sys.argv[2])].astype(float); r = read(sys.argv[3], 0, 600, 1, 44100)[0].astype("f4"); n = int(.4*44100); R = int(.4*44100)
for p in sys.argv[4:]:
    p, how = (p.split(":")+["st"])[:2]; p = float(p); y = r if p == 1 else own.st(own.rs(r, p), p) if p < 1 else own.rs(own.st(r, p), p)
    if how == "plain": y = own.rs(r, p)
    lo, hi = (40, 600) if p < .5 else (150, 2500); so = butter(3, [lo, hi], "band", fs=44100, output="sos"); a = sosfiltfilt(so, x); b = sosfiltfilt(so, np.asarray(y, float)); m = min(len(a), len(b)); c = np.arange(R+1, m-n-R-1, 22050); c, V, L, S2 = look(a[:m], b[:m], c, n, R); h = np.bincount((L+R)//8, minlength=2*R//8+1); k = int(h.argmax()); near = np.abs(L-np.median(L[(L+R)//8 == k])) < 8
    print("  pitch x %.4f %s: %d windows, best places within 8 samples of one distance (%d samples): %d (by chance %.1f); likeness there %.3f, sign + in %.0f%%; elsewhere %.3f" % (p, how, len(c), np.median(L[near]), near.sum(), len(c)*16/(2*R), np.median(np.abs(V[near])), 100*(V[near] > 0).mean(), np.median(np.abs(V[~near])) if (~near).any() else 0), flush=True)
