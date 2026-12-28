"""end.py BROAD.npy : how long is the filler after the manifest at the end of BROAD? The filler PADDINGXXPADDING is laid letter by letter from the end of the manifest on; the last place where it fits is the end of the file (or of the cut)."""
import sys, numpy as np
x = np.load(sys.argv[1], mmap_mode="r"); R = 4419.19; FS = 44100
M = '<assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0">\r\n  <trustInfo xmlns="urn:schemas-microsoft-com:asm.v2">\r\n    <security>\r\n      <requestedPrivileges>\r\n        <requestedExecutionLevel level="asInvoker" uiAccess="false"></requestedExecutionLevel>\r\n      </requestedPrivileges>\r\n    </security>\r\n  </trustInfo>\r\n</assembly>'
T = (M+"PA"+"PADDINGXXPADDING"*80).encode(); b = np.frombuffer(T, "u1").astype("f8"); best = (9e9,)
for t0 in np.arange(3197.950, 3197.960, 1/R/10):
    s = (t0+np.arange(300)/R)*FS; h = np.floor(s).astype(int); q = s-h; y = (np.asarray(x[h], "f8")*(1-q)+np.asarray(x[h+1], "f8")*q)/16384*128+128; e = np.sqrt(np.mean((y-b[:300])**2)); best = min(best, (e, t0))
e, t0 = best; print("manifest", len(M), "letters, begins %.4f s, misfit at whole values %.1f" % (t0, e))
n = 1200; s = (t0+np.arange(n)/R)*FS; h = np.floor(s).astype(int); q = s-h; y = (np.asarray(x[h], "f8")*(1-q)+np.asarray(x[h+1], "f8")*q)/16384*128+128; d = np.abs(y-b[:n])
for k in range(len(M)-13, 700, 16): print("letters %4d to %4d: mean miss %6.1f, mean height %6.1f, spread %5.1f" % (k, k+16, d[k:k+16].mean(), y[k:k+16].mean(), y[k:k+16].std()))
