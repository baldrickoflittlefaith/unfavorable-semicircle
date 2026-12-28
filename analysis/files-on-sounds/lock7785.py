"""lock7785.py WORK LOCK.f32 : the highest GSM score, 0.291 at the end of Hearthstone build 7785: how many marks carry it, and what luck gives: the blocks of 1,024 bytes of the same end shuffled, 40 times."""
import sys, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H+"/../lock-right2", H+"/../lock-right"]
from screen2 import screen2, forms; from screen import pattern, FIRST
W = sys.argv[1]; r = pattern(sys.argv[2])[FIRST:]; q = [l.split("\t") for l in open(W+"/n2.tsv") if "7785.exe" in l][0]; B = np.memmap(W+"/c.bin", "u1", "r"); a = np.asarray(B[int(q[0]):int(q[0])+int(q[1])]); g = forms(a, 30)[1][347747:347747+len(r)]; s = r[:len(g)]
print("frames", len(g), "marks in the file", int(g.sum()), "in LOCK", int(s.sum()), "together", int((g*s).sum()), "expected by chance %.1f" % (g.sum()*s.sum()/len(g))); e = a[-(2430+6541)*33:]; print("the end alone:", screen2(r, e)); R = np.random.default_rng(1); print("shuffled blocks:", sorted((round(screen2(r, e[:len(e)//1024*1024].reshape(-1, 1024)[R.permutation(len(e)//1024)].reshape(-1))[0], 3) for _ in range(40)), reverse=True)[:12])
