"""Control for test 2: known pictures 100 wide, lost at the season's own gaps, of which the clock is given a share f; and a clock as poor as BRILL's.   control.py > control.txt"""
from lib import *; from PIL import Image
D = 'sources/community-wiki/docs/'; PIC = [D + 'Hand_With_Reflecting_Sphere.jpg', D + 'june_22_brill_composite.jpg', D + 'Under1.jpg', D + 'Wikipedia_art_screencap.jpg', 'findings/bering.png']
LOST = {'4': .32, '5': .30, '6': .31, '7b': .22, '9': .36, '10': .33, '16': .05, '17': .05}; COP = 300
def picture(i, h, mirror): a = np.asarray(Image.open(PIC[i]).convert('RGB').resize((100, h), Image.BOX), float); return (a[:, ::-1] if mirror else a).reshape(-1, 3)
r1 = lambda y: float((y[1:] * y[:-1]).sum() / (y * y).sum())
def case(i, m, true, want, r):
    n = len(true); p = np.arange(n) + np.cumsum(true); x = picture(i, p[-1] // 100 + 1, m)[p]; x = x[np.argsort(np.arange(n) + r.uniform(0, 2, n), kind='stable')]; y = flat(x); q = r1(y)
    return flat(y + r.normal(size=y.shape) * np.sqrt(max(q / max(want, .02) - 1, 0) / 3))
def judge(y, k, r): s, w = score(y, k); c = np.array([score(y, slid(k, r))[0] for _ in range(COP)]); return s > c.max(), w, (s - c.mean()) / c.std()
for s in SEASONS:
    x, t = clock(s); want = r1(flat(x)); call = rule(t, 'D'); n = len(t); print(f'season {s}: {n} videos, neighbours {want:.2f}, {call.sum()} gaps called', flush=True)
    for f in (1, .75, .5, .25, 0, 'poor clock'):
        R = []
        for i in range(5):
            for m in (0, 1):
                r = np.random.default_rng([int(s.strip('b')), i, m, 9 if f == 'poor clock' else int(f * 4)])
                if f == 'poor clock': true = r.geometric(1 - LOST[s], n) - 1; true[0] = 0; k = np.where(true > 0, r.random(n) < .72, r.random(n) < .19).astype(int); k[0] = 0
                else:
                    k = call; u = np.repeat(np.arange(n), k); keep = r.random(len(u)) < f; true = np.bincount(np.where(keep, u, r.integers(1, n, len(u))), minlength=n)
                y = case(i, m, true, want, r); R.append(judge(y, k, r) + (score(y, 0 * k)[1],))
        print(f'   {f if isinstance(f, str) else f"clock right in {f:.0%}"}: passed {sum(a[0] for a in R)} of 10; width named {sorted(a[1] for a in R)}, 98 to 102 in {sum(98 <= a[1] <= 102 for a in R)}; middle distance from the slid copies {np.median([a[2] for a in R]):.1f}; without gaps {sorted(a[3] for a in R)}', flush=True)
