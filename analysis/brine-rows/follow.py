"""follow.py BYTES FILE ...: the mean rows of BRINE 12 (values 9,936 on by 432; 44,048 on by 256) against every place of each file. Control: the file reversed."""
import sys, numpy as np, scipy.signal as ss
u = np.load(sys.argv[1]+"/12.npy").astype(float); Q = {432: np.median(u[9936:9936+77*432].reshape(77, 432), 0), 256: np.median(u[44048:44048+34*256].reshape(34, 256), 0)}
def best(f, q):
    m = len(q); q = (q-q.mean())/np.linalg.norm(q-q.mean()); out = []; c = np.cumsum(np.r_[0., f]); d = np.cumsum(np.r_[0., f*f]); sd = np.sqrt(np.maximum(d[m:]-d[:-m]-(c[m:]-c[:-m])**2/m, m*400)); g = ss.oaconvolve(f, q[::-1], "valid")/sd
    for _ in range(4): k = int(g.argmax()); out.append((round(float(g[k]), 3), k)); g[max(0, k-8):k+9] = 0
    return out
for f in sys.argv[2:]:
    x = np.fromfile(f, np.uint8).astype("f8")
    for R, q in Q.items(): r = np.r_[q[R//2:], q[:R//2]]; print("/".join(f.split("/")[-3:]), R, "row:", best(x, q), "| row begun half way:", best(x, r)[:2], "| reversed file:", best(x[::-1], q)[0], flush=True)
