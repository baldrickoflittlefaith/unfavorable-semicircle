"""held_control.py : the control of held.py again, written after it found only 43 of 60 pieces. Silent places are avoided, and a piece counts as found if the search gives 0.8 or more at any place (a repeating sound has many right places). Files under an hour."""
from common import *; exec(open("analysis/lock-under-voice/held.py").read().split("found = []")[0].split('import json', 1)[1].split("L = dec")[0].replace("R = 2000", "import json; R = 2000")); src = open("analysis/lock-under-voice/held.py").read(); exec("def best"+src.split("def best", 1)[1].split("found = []")[0])
rng = np.random.default_rng(4); n = bad = 0
for f in sorted(f for f in glob.glob("one-offs/**/*.*", recursive=True) if f.rsplit(".", 1)[1] in ("webm", "mkv", "mp4", "m4a")):
    try: X = dec(f, 2, T=3600, r=R)[:, 0]
    except Exception: continue
    for k, b in sys_b.items():
        if len(X) < 60*R: continue
        y = bp(X, *b, R)
        if rms(y) < 1e-4: continue
        for t in range(200):
            a = int(rng.integers(5*R, len(y)-5*R)); pc = y[a:a+2000]
            if rms(pc) > .5*rms(y): break
        w = bp(rng.normal(0, 1, 2400), *b, R)[200:2200]; m, j = best(pc+.5*rms(pc)*w/rms(w), y); n += 1
        if m < .8: bad += 1; print("missed", os.path.basename(f)[:28], k, round(m, 2), "place off", j-a)
print("control pieces found:", n-bad, "of", n)
