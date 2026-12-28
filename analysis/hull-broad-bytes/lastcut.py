"""lastcut.py DIR : how far back does the clock of the manifest run without a jump? Best start of stretches of 1.5 s against the grid of the manifest. Run: PYTHON -B lastcut.py DIR"""
import sys; from solver import *
x = np.load(sys.argv[1]+"/broad.npy", mmap_mode="r")
for R in (4419.17, 4419.19, 4419.21):
    o = []
    for t in np.arange(3095, 3198.2, 1.5):
        k = np.round((t+np.arange(0, 1.4, .035)-3197.9552)*R); E = starts(x, 3197.9552+k/R, R, 120, k=20).clip(0); m = np.median(E, 0) if np.median(E) > .3 else E.mean(0); z = ((m.max()-m)*np.exp(2j*np.pi*np.arange(20)/20)).sum(); o.append((t, np.angle(z)/2/np.pi, m.max()/max(m.min(), .01)))
    print("rate %.2f: second:start(worst/best misfit) " % R+" ".join("%.0f:%.2f(%.1f)" % q for q in o), flush=True)
