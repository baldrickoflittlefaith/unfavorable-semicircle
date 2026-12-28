"""fit.py DIR : misfit at the right rate and at wrong ones, each window with its own best start. Run: PYTHON -B fit.py DIR"""
import sys; from solver import *
D = sys.argv[1]
for n, R, pl in (("hull", 1829.76, ((1, 10.5), (12.2, 3.5), (16.2, 4))), ("broad", 4419.2, ((96, 14), (400, 12), (750, 15), (1229, 55), (1560, 60), (1880, 100), (2980, 60)))):
    x = np.load("%s/%s.npy" % (D, n), mmap_mode="r")
    for a, d in pl:
        for N in (120, 240):
            t = np.linspace(a, a+d-N/R, 60); o = []
            for q in (1, .98, .99, .995, 1.005, 1.01, 1.02): E = starts(x, t, R*q, N); o.append((q, np.median(E.min(1)), np.median(E.max(1)), abs(np.exp(2j*np.pi*(E.argmin(1)/20-t*0)).mean())))
            print("%-5s %5.0f s windows of %d: " % (n, a, N)+" | ".join("x%.3f %.2f (worst start %.2f)" % q[:3] for q in o), flush=True)
