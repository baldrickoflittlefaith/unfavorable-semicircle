"""Test 1 of CHECKS.txt: the six rules where the lost numbers are known, and the opening of season 7b"""
from lib import *; rng = np.random.default_rng(1)
ms = lambda i: (int(i) >> 22) + 1288834974657
def show(name, t, true):
    """true: lost numbers just before each video"""
    d = np.diff(t); p = usual(d); g = true[1:]; print(f'\n{name}: {len(t)} videos, {g.sum()} lost at {(g > 0).sum()} places; usual pause {np.median(d[g == 0]):.1f} s, middle half {np.percentile(d[g == 0], 25):.1f} to {np.percentile(d[g == 0], 75):.1f}; at one lost number {np.median(d[g == 1]):.1f} s; pauses of 1.5 times the usual or more: {(d >= 1.5 * p).sum()}')
    for r in RULES:
        k = rule(t, r); f = np.minimum(k, true).sum(); s = [np.minimum(np.r_[0, np.roll(k[1:], int(u))], true).sum() for u in rng.integers(50, len(k) - 50, 1000)]; n = k.sum()
        print(f'  {r}: gaps placed {n}; right {f} of {g.sum()} lost ({f / g.sum():.0%}), {f / max(n, 1):.0%} of the gaps; slid lists {np.mean(s):.1f}, as many in {np.mean(np.array(s) >= f):.1%} | counts: {bool(.5 * g.sum() <= n <= 2 * g.sum())}, places: {bool(f >= g.sum() / 2 and f >= n / 2)}', flush=True)
b = np.array(sorted((int(r['time_utc_epoch']), int(r['number'])) for r in csv.DictReader(open('analysis/videos.csv', encoding='utf-8')) if r['series'] == 'brill')); num = np.sort(b[:, 1]); true = np.r_[0, np.diff(num) - 1]
show('BRILL, times in order', b[:, 0].astype(float), true)     # position in time order against position in number order
N = sorted((int(n), ms(t) / 1000) for n, t in re.findall(r"</td><td>(\d+)</td>.*?status/(\d+)'", open('analysis/tweets/nil.html', encoding='utf-8', errors='replace').read())); n, t = map(np.array, zip(*N)); show('NIL', t, np.r_[0, np.diff(n) - 1])
R = [(int(r['position']), DT.datetime.strptime('20' + r['file'][:12], '%Y%m%d%H%M%S').timestamp()) for r in csv.DictReader(open('transcripts/twitter/point-positions.csv'))]; R.sort(); n, t = map(np.array, zip(*R)); show('POINT from 2562', t, np.r_[0, np.diff(n) - 1])
print('\nThe eight seasons: pauses in seconds')
for s in SEASONS:
    x, t = clock(s); d = np.diff(t); p = usual(d); st_ = d > 10 * p
    print(f'  {s}: {len(t)} videos; usual {np.median(d):.0f}, middle half {np.percentile(d, 25):.0f} to {np.percentile(d, 75):.0f}; 1.5 times or more {(d >= 1.5 * p).mean():.0%}; stops {st_.sum()}; lost by rule ' + ', '.join(f'{r} {rule(t, r).sum()} ({rule(t, r).sum() / (len(t) + rule(t, r).sum()):.0%})' for r in RULES))
src = open('analysis/straighten/seven.py').read(); sys.argv = ['x']; exec(src[src.index('a,_,_='):src.index('if len(sys.argv)')]); need = np.maximum(da - db, 0); _, tt = clock('7b')
print(f'\nSeason 7b opening: {need.sum()} losses proved at {(need > 0).sum()} of {len(need)} steps')
for r in RULES:
    k = rule(tt, r); got = lambda s: np.array([k[u + 1 + s:v + 1 + s].sum() for u, v in zip(j, j[1:])]); f = need > 0; h = lambda s: (np.minimum(got(s), need).sum(), (got(s)[f] > 0).mean(), (got(s)[~f] > 0).mean()); v = h(0); sl = [h(u)[0] for u in range(1, 61)]
    print(f'  {r}: {v[0]} of the proved losses have a gap in the same step; slid {np.mean(sl):.1f}, below the true one in {np.mean(np.array(sl) < v[0]):.0%}; steps with a gap: {v[1]:.0%} where a loss is proved, {v[2]:.0%} elsewhere')
