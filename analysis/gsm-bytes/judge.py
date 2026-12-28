"""Step 2's marks.  PY -I -B judge.py WORK program unreal > calibration.txt   (WORK/r_NAME.npz from read.py; NAME_help: with the true state given)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from common import *
W_ = sys.argv[1]; own = np.array(NAMES)[OWN]; O = []; EE = []; CL = []
for nm in sys.argv[2:]:
    r = np.load(f"{W_}/r_{nm}.npz"); by = np.load(f"{W_}/{nm.split('_')[0]}.npz")["bytes"]; T = np.array([bits(unpack(by[a])) for a in r["frame"]]); ok = (r["q"] > .5) == T; f = ok.mean(1); dead = np.array([sum(7 for v in unpack(by[a])[8::17] if v < 40 or v > 120)/260 for a in r["frame"]])
    print(f"{nm}: good frames {len(f)}; bits right: median {np.median(f):.3f}, mean {f.mean():.3f}; frames with at least 80% right: {(f >= .8).sum()} ({(f >= .8).mean():.0%}; mark 50%) -> {'PASS' if (f >= .8).mean() >= .5 else 'FAIL'}; always answering the commoner bit of each place would give {np.maximum(T.mean(0), 1-T.mean(0)).mean():.3f}")
    print("   by number:", ", ".join(f"{k} {ok[:, own == k].mean():.2f}" for k in ("LAR", "lag", "gain", "grid", "size", "pulse")), f"| lag bits outside 40-120, not audible: {dead.mean():.1%} of all bits")
    O.append(ok); EE.append(r["E"]); CL.append(r["clip"])
ok = np.concatenate(O); E = np.concatenate(EE); print("solved = error under 1.5 for each sample (E < 240)")
for lo, hi in ((0, 240), (240, 1000), (1000, 1e9)):
    s = (E >= lo) & (E < hi)
    if s.any(): f = ok[s].mean(1); print(f"   E {lo} to {hi:.0f}: {s.sum()} frames, bits right median {np.median(f):.3f}, {(f>=.8).sum()} with 80% or more, LAR bits {ok[s][:, :36].mean():.2f}")
cl = np.concatenate(CL)
for lo, hi in ((0, .05), (.05, .3), (.3, 1.01)):
    s = (cl >= lo) & (cl < hi); f = ok[s].mean(1); print(f"   samples near full scale {lo:.0%} to {min(hi, 1):.0%}: {s.sum()} frames, bits right median {np.median(f):.3f}, {(f>=.8).sum()} with 80% or more")
