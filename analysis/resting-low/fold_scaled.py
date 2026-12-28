"""fold_scaled.py : drift.py for FOLD with its volume of 0.956 taken off. Run: PYTHON -B fold_scaled.py"""
from drift import *
x = (read("FOLD")*128)
c, b = np.histogram(x[4*FS:20*FS], bins=np.arange(-128, -100, .25)); fl = b[c.argmax()]+.125; print("floor at %.2f of -128: volume %.4f" % (fl, fl/-128)); x = x/(fl/-128)+128
for t, J in ((.5, 180), (4, 300), (21, 250), (27, 500)):
    for R in range(3600, 3950, 50): a, z, o, m, q = drift(x[int(t*FS):], float(R), J=J); print("FOLD %4.1f s, %d pieces, assumed %d: rate %.2f strength %.2f (next %.2f) misfit %.2f, worst/best %.2f" % (t, J, R, a, z, o, m, q), flush=True)
