"""Reads the bytes of held GSM blocks out of a sound, frame after frame; the decoder's state is carried as read (each chain starts from an end state of the frame before, drawn by likelihood).
  PY -I -B read.py WORK SO SOUND OUT.npz FIRST LAST CHAINS STEPS EVERY HOT [OPT] [fresh|truestate]
SOUND: a test sound NAME (WORK/NAME.npz from mk.py) or clip:KEY (analysis/season15/inputs/noise.pkl, from the project folder). OPT: see solve.cpp. fresh: every frame starts from rest. truestate: help, the true state before each frame is given (diagnosis only)."""
import sys, os, json, pickle, time; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
W_, so, name, out_, i0, i1, n, steps, ev, hot = sys.argv[1:11]; i0, i1, n, ev = int(i0), int(i1), int(n), int(ev); hot = float(hot); steps = [int(v) for v in steps.split(",")]; opt = int(sys.argv[11]) if len(sys.argv) > 11 else 0
S = Solver(W_ + "/" + so); S.l.setopt(opt); truth = None
if name.startswith("clip:"):
    G = json.load(open("analysis/season15/files/gsm_frames.json"))[name[5:]]; N = pickle.load(open("analysis/season15/inputs/noise.pkl", "rb")); y = [o["a"][:, 0] for m, o in N.items() if m.startswith(name[5:])][0].astype(float)[1152:]; A = G["accepted_frames"] + [G["frames"]]
else:
    d = np.load(f"{W_}/{name}.npz"); y = d["y"]; A = list(d["A"]) + [len(y)//160]; truth = d["bytes"] if "bytes" in d else None
st = fresh(n); R = dict(frame=[], reps=[], E=[], med=[], q=[], clip=[], left=[], best=[]); ts = fresh(); rng = np.random.default_rng(0); tt = time.time()
for i, (a, c) in enumerate(zip(A, A[1:])):
    if i < i0 or i >= i1: continue
    if "truestate" in sys.argv: st = np.repeat(ts, n); S.decode(unpack(truth[a]), ts)
    m, e, ed = held(y, a, c)
    if np.abs(m).max() < .01: R["frame"].append(a); R["reps"].append(c-a); R["E"].append(-1); R["med"].append(-1); R["q"].append(np.full(260, .5)); R["clip"].append(0); R["left"].append(0); R["best"].append(np.zeros(76, int)); continue
    pr, mm = problem(m, e, ed); e0 = (pr[3][1]**2).sum(); lr = S.lars(m, e, ed, st[:16], 32, 400, end=2, seed=i+1)[0]
    o, E, fr, s2 = S.solve(pr, st, steps, seed=i+1, m=mm, every=ev, hot=max(20, e0*hot), lar=lr, pw=(.6, .4, .2, 0)); w = np.exp(-(E - E.min())/2); w /= w.sum(); q = w @ np.array([bits(x) for x in o])
    k = int(E.argmin()); b0 = st[fr[k]:fr[k]+1].copy(); snd = S.decode(o[k], b0)/32768; F1, F2 = np.fft.rfft(m)[1:55], np.fft.rfft(m - snd)[1:55]; left = (abs(F2)**2).sum()/(abs(F1)**2).sum(); st = s2[rng.choice(n, n, p=w)] if "fresh" not in sys.argv else fresh(n)
    # left: share of the block's power below 15 kHz that the best frame doesn't explain
    R["frame"].append(a); R["reps"].append(c-a); R["E"].append(E.min()); R["med"].append(np.median(E)); R["q"].append(q); R["clip"].append((np.abs(m) > .93).mean()); R["left"].append(left); R["best"].append(o[k])
    t_ = ""
    if truth is not None: T = bits(unpack(truth[a])); ok = (q > .5) == T; t_ = f"bits {ok.mean():.3f} LAR {ok[:36].mean():.2f}"
    print(f"{i} block {a} rep {c-a} clip {R['clip'][-1]:.2f} e0 {e0:.0f} E {E.min():.0f} left {left:.5f} {t_} {time.time()-tt:.0f}s", flush=True)
    np.savez(out_, **{k: np.array(v) for k, v in R.items()})
