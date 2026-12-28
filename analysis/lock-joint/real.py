"""real.py LOCK.f32 [icons] : the test of CHECKS.txt on LOCK, run once after part 2 was written. With `icons`: the comparison of Hearthstone.exe with the engine's plain player on OLD passages (stage 5)."""
import sys; from os.path import dirname, abspath; H_ = dirname(abspath(__file__)); sys.path.insert(0, H_); from joint import *; from files import F
S = np.memmap(sys.argv[1], "<f4", "r").reshape(-1, 2)[:, 0]; TOP = 11236451; lev = {"H": .0067, "D": .0067}; T = passages(); h = np.fromfile(F["Hearthstone 9166"], np.uint8)
def by_icon(n):                                                # another build, laid so that its own icon is heard when Hearthstone's is
    b = open(F[n], "rb").read(); p = 11234624 - 131072; i = b.find(h[p:p + 256].tobytes()); assert i > 0 and b.find(h[p + 60000:p + 60256].tobytes()) == i + 60000; return load(F[n], TOP + i - p)
if __name__ == "__main__":
    os.makedirs(H_ + "/lock", exist_ok=True); H, D = load(F["Hearthstone 9166"], TOP), load(F["DOOM3 1.3.1"]); fam = [("Unity player", load(F["Unity player"], TOP), 0)] + [(n, by_icon(n), 0) for n in ("Hearthstone 8834", "Hearthstone 8416", "Hearthstone 9554", "Hearthstone 7234")]
    if len(sys.argv) > 2: jobs = [("icons", "H", D, [("Hearthstone.exe 9166", H, 0)] + fam, ["node", "jfxwebkit 8u51", "Qt5Core", "CNC3", "DOOM3Ded 1.3.1", "gamex86 122"], [t + .0 for t in range(101, 372, 10)])]
    else: jobs = [("doom", "D", H, [("DOOM3.exe 1.3.1", D, 0), ("wrong place", D, -150000), ("forwards", D[::-1].copy(), 0)], ["DOOM3Ded 1.3.1", "gamex86 122", "gamex86 12", "CNC3", "node", "jfxwebkit 8u51", "Qt5Core"], T),
                  ("hearthstone", "H", D, [("Hearthstone.exe 9166", H, 0), ("wrong place", H, -150000), ("forwards", H[::-1].copy(), 0)] + fam, ["jfxwebkit 8u51", "Qt5Core", "Qt5Gui", "node", "CNC3", "DOOM3Ded 1.3.1", "gamex86 122"], T)]
    for name, role, given, c, ot, times in jobs:
        others = {o: load(F[o]) for o in ot}; c = c + ([(o, others[o], 0) for o in ot] if name != "icons" else []); open(f"{H_}/lock/{name}.names", "w").write("\n".join(n for n, *_ in c)); run(S, given, c, role, others, times, lev, save=f"{H_}/lock/{name}.txt"); print(name, "done", flush=True)
