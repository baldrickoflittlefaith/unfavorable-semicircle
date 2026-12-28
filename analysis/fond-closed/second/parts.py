"""Second check: the error by stretches of 100 squares, for the published body with every square of the list placed. Run: python3 parts.py"""
import own; from own import *
own.SKIP = 30.; c = colors(); U, ok = usable(c); I, _ = body(); R = match(I, U, ok); print("numbers of the list, usable colors, median error in degrees, share under 1.1 degrees; stretches under 0.85 only")
low = 0
for a in range(0, 7600, 100):
    w = np.full(7600, -1); w[a:a + 100] = R["who"][a:a + 100]; e, _ = errors(w, R["P"], R["kind"], R["way"], U, ok); x = np.mean(e < 1.1)
    if x < .85: print(f"  {a:5d} to {a + 99:5d}  {len(e):4d}  {np.median(e):6.2f}  {x:.2f}"); low += 1
print("stretches of 100 under 0.85:", low, "of 76")
d = np.full(7600, np.nan)
for i in np.where(R["who"] >= 0)[0]:
    if ok[i].any(): w = np.full(7600, -1); w[i] = R["who"][i]; d[i] = np.median(errors(w, R["P"], R["kind"], R["way"], U, ok)[0])
print(f"squares with a usable color {np.isfinite(d).sum()}; their median color within 1.1 degrees {np.nansum(d < 1.1):.0f}, within 1.5 {np.nansum(d < 1.5):.0f}, more than 3 away {np.nansum(d > 3):.0f}")
