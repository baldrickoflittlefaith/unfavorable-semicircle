"""s15filter.py WORK PROJECT > s15filter.txt: the controls of s15adpcm.py through stronger filters first."""
import sys; src = open(__file__.replace("s15filter", "s15adpcm")).read().split("for n in (1, 2):")[0]; exec(src)
from scipy.signal import butter, sosfiltfilt
FIR = np.load(P+"/analysis/season15/ue4/firbase.npy").ravel(); fl = {"season 15 filter": lambda x: np.convolve(x, FIR/abs(FIR.sum()), "same")}
for c in (14000, 11000, 8000): fl["low-pass %d" % c] = lambda x, c=c: sosfiltfilt(butter(4, c, fs=44100, output="sos"), x)
for n, g in fl.items():
    for k in (0, 1):
        for q in ("jpeg1", "jpeg2", "program"): y = g(dec(B[q], k)); show("ours_%s-%s" % (q, "VOX IMA".split()[k]), n, m(aac(y*.8/max(1, np.percentile(abs(y), 99.9)), 1)))
