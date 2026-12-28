"""delays.py ID CHANNEL START END [N] : the strongest distances at which the evened sound resembles itself (0.05 s to a third of the stretch), over the whole stretch. A mix of loops gives one ladder for each loop, with the share of that loop in the mix; pieces in free order give weak distances at multiples of the piece only."""
import sys, numpy as np, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from recur import *
ID, c, a, b = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]); K = int(sys.argv[5]) if len(sys.argv) > 5 else 14; q = [l.rstrip("\n").split("\t") for l in open(P/"analysis/side-difference/list.tsv") if l.startswith(ID)][0]
x = load(q[-1], min(2, int(q[2]))); y = whiten(x[:, min(c, x.shape[1]-1)])[int(a*R):int(b*R)].astype("f4"); n = len(y); M = 1 << int(np.ceil(np.log2(2*n))); F = torch.fft.rfft(torch.tensor(y, device=dev), M); r = torch.fft.irfft(F.abs()**2, M)[:n//3].cpu().numpy(); r = r/r[0]*n/(n-np.arange(len(r))); r[:int(.05*R)] = 0; s = np.std(r[int(.05*R):]); o = []
while len(o) < K:
    i = int(r.argmax()); o.append("%.4f (%.2f)" % (i/R, r[i])); r[max(0, i-40):i+40] = 0
print(q[-1].split("/")[-1][:40], "channel", c, "%g to %g s; scatter %.3f; strongest distances (likeness):" % (a, b, s), ", ".join(o))
