"""knowns.py WORK UNSTRETCHED : makes the labelled ordinary tones and WORK/known.tsv, the known cases."""
import sys, pathlib, numpy as np
P = pathlib.Path(__file__).resolve().parents[2]; W = pathlib.Path(sys.argv[1]); U = sys.argv[2]; SR = 44100; rng = np.random.default_rng(5); o = []
def add(i, kind, path, sec, ch=1): o.append(f"{i}\t{sec:.1f}\t{ch}\t{kind}\t{path}\n")
def save(i, x, kind="ordinary (ours)"): np.save(W/(i+".npy"), (x/np.abs(x).max()*.7+rng.normal(0, 2e-4, len(x))).astype("f4")); add(i, kind, str(W/(i+".npy")), len(x)/SR)
t = np.arange(SR)/SR; env = np.minimum(1, np.minimum(t, 1-t)*50)
wave = {"sine": np.sin, "square": lambda a: np.sign(np.sin(a))*.8+.2*np.sin(a), "saw": lambda a: (a/2/np.pi) % 1-.5}
def soft(f, odd): return sum(np.sin(2*np.pi*f*h*t)/h for h in range(1, int(15000/f)+1, 1+odd))
for k, od in (("softsquare", 1), ("softsaw", 0)):
    save("random60_"+k, np.concatenate([soft(f, od)*env for f in np.exp(rng.uniform(np.log(110), np.log(6000), 60))]))
    save("scale60_"+k, np.concatenate([soft(440*2**(n/12), od)*env for n in range(-24, 36)]))
for k, g in wave.items():
    save("random60_"+k, np.concatenate([g(2*np.pi*f*t)*env for f in np.exp(rng.uniform(np.log(110), np.log(6000), 60))]))
    save("scale60_"+k, np.concatenate([g(2*np.pi*440*2**(n/12)*t)*env for n in range(-24, 36)]))
T = np.arange(60*SR)/SR; save("slide", np.sin(2*np.pi*(200*T+30*T**2)))
from scipy.signal import butter, sosfilt
for c in (100, 400): save(f"slownoise{c}", sosfilt(butter(4, c, fs=SR, output="sos"), rng.normal(0, 1, len(T))))
w = np.interp(T, np.arange(0, 61, 2), np.exp(rng.uniform(np.log(20), np.log(80), 31))); save("wander", np.sin(2*np.pi*np.cumsum(w)/SR)+.3*np.sin(4*np.pi*np.cumsum(w)/SR+1))
for h in (50, 60):
    for e in (0, .0005): save(f"hum{h}_{e}", sum(np.sin(2*np.pi*h*(1+e)*k*T+k)/k for k in range(1, 60)))
for r in ("form0", "form1", "form2"): add("restored_"+r, "file", f"{U}/{r}.npy", 897)
add("restored_neo", "other", f"{U}/neo.npy", 30, 2)
for r in ("greensleeves", "saints", "joy", "robotvoice", "fdr", "alsavoice"): add("own_"+r, "ordinary (ours)", f"{U}/{r}.npy", 40)
S15 = {l.split()[0] for l in open(W/"s15ids.txt")}; seen = 0
for l in open(P/"analysis/depth-elsewhere/list.tsv"):
    i, d, c, _, f = l.rstrip("\n").split("\t"); n = f.split("/")[-1]
    if i in S15: kind = "file (season 15)"
    elif "♐FORM" in n: kind = "file (posted)"
    elif any(k in n for k in ("LOVE-", "DELOCK-Nt", "NODE", "alphabet (")): kind = "ordinary"
    elif "clips/brill" in f and float(d) < 6: kind = "ordinary (voice)"
    else: continue
    o.append(f"{i}\t{d}\t{c}\t{kind}\t{f}\n")
open(W/"known.tsv", "w").writelines(o); print(len(o))
