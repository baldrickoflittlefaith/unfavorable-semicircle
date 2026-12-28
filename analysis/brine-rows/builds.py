"""builds.py FILE OTHER ...: how alike are two builds of one library? Pieces of 4,096 bytes from FILE's code (600, evenly spread) with the error of the sound (12) added, sought in each OTHER as whole.py seeks BRINE."""
import sys, os, numpy as np, torch; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import whole; from lay import flat
a = np.fromfile(sys.argv[1], np.uint8); rng = np.random.default_rng(5); A = np.linspace(2e4, 41.2e6, 600).astype(int)
for W in (4096, 256):
    whole.W = W; u = flat(a.astype(float)+rng.normal(0, 12, len(a))); q = torch.tensor(np.stack([u[x:x+W] for x in A]), device="cuda")
    for f in sys.argv[2:]: v, p = whole.search(q, torch.tensor(flat(np.fromfile(f, np.uint8)), device="cuda")); print("/".join(sys.argv[1].split("/")[-4:]), "in", "/".join(f.split("/")[-4:]), "pieces of", W, "at 0.8 or more: %.1f%%, 0.9: %.1f%%, middle %.2f" % (np.mean(v >= .8)*100, np.mean(v >= .9)*100, np.median(v)), flush=True)
