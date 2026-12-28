"""coordinator_check.py RETIO.webm : written apart from course.py. How fast does the moving layer of RETIO fall, part by part? The record is not removed.
Spectrogram in 1/8 semitones from 100 to 700 Hz every 0.25 s; the average over 12 s round each moment is taken off (steady filter, long notes of the record); values clipped.
For each part of 24 s: likeness of every moment with the moment 3 s later, moved by -4 to +4 semitones. The record moves nothing on average, so its share is the same for both signs: up minus down is printed, and its best fall.
Control: the same with the time order of 3 s blocks shuffled, 100 times: highest value of the difference."""
import sys, subprocess, numpy as np
from scipy import ndimage as N
R = 4000; x = np.frombuffer(subprocess.run(["ffmpeg","-nostdin","-v","error","-i",sys.argv[1],"-ac","1","-ar",str(R),"-f","f32le","-"],capture_output=True).stdout,"<f4")
n = 2048; hop = R//4; fr = np.arange(0, len(x)-n, hop); S = np.abs(np.fft.rfft(x[fr[:, None]+np.arange(n)]*np.hanning(n), 4*n)); f = 100*2**(np.arange(0, 12*np.log2(7), .125)/12)
L = np.log(np.stack([np.interp(f, np.arange(S.shape[1])*R/4/n, s) for s in S])+1e-4); L = L-N.uniform_filter1d(L, 49, axis=0); L -= L.mean(1, keepdims=True); L = np.clip(L, -2, 2); lag = 12; K = 32
def cur(A, B): return np.array([(A[:, max(0, k):A.shape[1]+min(0, k)]*B[:, max(0, -k):A.shape[1]+min(0, -k)]).mean() for k in range(-K, K+1)])/np.sqrt((A**2).mean()*(B**2).mean())
rng = np.random.default_rng(0)
for a in range(4, 173, 24):
    A = L[a*4:(a+24)*4-lag]; B = L[a*4+lag:(a+24)*4]; c = cur(A, B); d = (c-c[::-1])[K+1:]; i = int(d.argmax()); m = []
    for _ in range(100): p = rng.permutation(len(B)//12); q = np.concatenate([np.arange(12)+12*j for j in p]); e = cur(A[:len(q)], B[q]); m.append(np.abs(e-e[::-1]).max())
    print("%3d to %3d s: best fall %.2f semitones in 3 s = %.3f a second, up less down %.3f; shuffled at most %.3f" % (a, a+24, (i+1)/8, (i+1)/24, d[i], max(m)))
