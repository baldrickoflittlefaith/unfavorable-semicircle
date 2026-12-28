"""dual_events.py OUTDIR: do DUAL's many events follow the loop of its own noise (1.1935553 s)? Added after they were seen. Rayleigh's measure R against 2,000 periods from 0.9 to 1.6 s."""
import sys, json, glob, numpy as np
for f in sorted(glob.glob(sys.argv[1]+"/minus/DUAL*.json")):
    d = json.load(open(f)); t = d["ta"]+np.array([e[0]+e[1]/2 for e in d["ev"]]); R = lambda T: abs(np.exp(2j*np.pi*t/T).mean()); P = np.array([R(T) for T in np.linspace(.9, 1.6, 2000)])
    print(d["name"], len(t), "events; R at 1.1935553 s %.3f; other periods middle %.3f, 99%% %.3f, highest %.3f" % (R(1.1935553), np.median(P), np.quantile(P, .99), P.max()))
