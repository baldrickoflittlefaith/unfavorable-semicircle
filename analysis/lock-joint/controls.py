"""controls.py A|B|C WORK : the test on a made mixture (mix.py), for both roles. Rows are saved to controls/."""
import sys; from os.path import dirname, abspath; H_ = dirname(abspath(__file__)); sys.path.insert(0, H_); from joint import *; from files import F
k, W = sys.argv[1:3]; S = np.memmap(f"{W}/{k}.f32", "<f4", "r"); T = passages()[::2]; lev = {"H": .0067, "D": .0067}; clock = {**CLOCK, "D": (CLOCK["D"][0], 1468., .803)}; cut = lambda n: load(F[n])[395212:]
h, d, vh, vd = {"A": ("Hearthstone 5834", "DOOM3Ded 1.3.1", ["Hearthstone 4944", "Hearthstone 7234"], []), "B": ("node", "gamex86 122", [], [f"gamex86 {i}" for i in ("1", "12", "104", "114", "132")]), "C": ("jfxwebkit 8u51", "Qt5Widgets", ["jfxwebkit 8u25"], [])}[k]
OT = {"A": ["node", "jfxwebkit 8u51", "gamex86 122", "Qt5Core", "Qt5Gui", "CNC3"], "B": ["Hearthstone 5834", "jfxwebkit 8u51", "DOOM3Ded 1.3.1", "Qt5Core", "Qt5Gui", "CNC3"], "C": ["Hearthstone 5834", "node", "DOOM3Ded 1.3.1", "gamex86 122", "Qt5Core", "CNC3"]}[k]
for role, x, y, vers in (("H", h, d, vh), ("D", d, h, vd)):
    get = cut if role == "H" else lambda n: load(F[n]); z = get(x); given = load(F[y]) if role == "H" else cut(y); others = {o: load(F[o]) for o in OT}
    c = [("right", z, 0), ("wrong place", z, -150000), ("forwards", z[::-1].copy(), 0)] + [("version " + v, get(v), 0) for v in vers] + [(o, others[o], 0) for o in OT]
    r = run(S, given, c, role, others, T, lev, clock, save=f"{H_}/controls/{k}-{role}.txt"); open(f"{H_}/controls/{k}-{role}.names", "w").write("\n".join(n for n, *_ in c)); print(k, role, "done", flush=True)
