"""gaps.py BROAD.npy : upper edge of the wave in the long gaps and, for comparison, in known stretches."""
import sys, numpy as np
x = np.load(sys.argv[1], mmap_mode="r"); fs = 44100
for a, b, k in ((1045, 1290, "gap"), (1612, 1756, "gap"), (2082, 2232, "gap"), (2276, 2352, "gap"), (2806, 2880, "gap"), (2972, 3104, "gap"), (704, 721, "gap"), (1880, 2030, "known"), (560, 700, "known"), (2600, 2720, "known")):
    u = np.asarray(x[a*fs:b*fs]).astype(float); p = np.mean([np.abs(np.fft.rfft((u[i:i+fs]-u[i:i+fs].mean())*np.hanning(fs)))**2 for i in range(0, len(u)-fs+1, fs//2)], 0); p = np.convolve(p, np.ones(15)/15, "same"); h = np.median(p[1800:2050]); lo = np.median(p[2300:2600]); e = 2050+int(np.argmax(p[2050:2600] < (h*lo)**.5)); print("%4d to %4d s %-5s edge %d Hz (fall %.0f dB)" % (a, b, k, e, 10*np.log10(h/lo)))
