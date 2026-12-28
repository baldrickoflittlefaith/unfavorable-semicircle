"""The addition after test 2: what does a lost video cost in time?   why.py > why.txt"""
from lib import *; rng = np.random.default_rng(5); x, tt = clock('7b')
src = open('analysis/straighten/seven.py').read()
G = dict(globals()); exec(src[src.index('a,_,_='):src.index('if len(sys.argv)')], G); j, da, db = G['j'], G['da'], G['db']; need = np.maximum(da - db, 0)
def fit2(T, held, lost, B=2000):
    A = np.c_[held, lost].astype(float); f = lambda i: np.linalg.lstsq(A[i], T[i], rcond=None)[0]; b = np.array([f(rng.integers(0, len(T), len(T))) for _ in range(B)]); return f(np.arange(len(T))), np.percentile(b[:, 1], [2.5, 97.5])
d = np.diff(tt); stop = d > 10 * usual(d); ok = np.array([not stop[u:v].any() for u, v in zip(j, j[1:])]); T = tt[j[1:]] - tt[j[:-1]]
(p, c), ci = fit2(T[ok], (db + 1)[ok], need[ok]); print(f"season 7b opening, {ok.sum()} steps without a stop, {need[ok].sum()} losses proved: {p:.1f} s for each video held, {c:.1f} s for each loss (95%: {ci[0]:.1f} to {ci[1]:.1f})")
E_ = []; L = db + 1 + need
for _ in range(200):
    q = int(rng.integers(600, len(tt) - L.sum() - 1)); e = np.r_[q, q + np.cumsum(L)]; t2 = tt[e[1:]] - tt[e[:-1]]; k = np.array([not stop[u:v].any() for u, v in zip(e, e[1:])])
    if k.sum() > 40: E_.append(np.linalg.lstsq(np.c_[db + 1, need][k].astype(float), t2[k], rcond=None)[0][1])
print(f'the same with videos taken out: {np.mean(E_):.1f} s for each, middle 95% {np.percentile(E_, 2.5):.1f} to {np.percentile(E_, 97.5):.1f}, {len(E_)} trials')
b = np.sort([int(r['time_utc_epoch']) for r in csv.DictReader(open('analysis/videos.csv', encoding='utf-8')) if r['series'] == 'brill']).astype(float)
print('series | usual, mean pause without stops | room for losses, for each video held | needed for a width of 100 | share of videos with a gap by rule E')
for s in ('BRILL',) + SEASONS:
    t = b if s == 'BRILL' else clock(s)[1]; d = np.diff(t); p = usual(d); k = d <= 10 * p; w = 0 if s == 'BRILL' else score(flat(clock(s)[0]), np.zeros(len(t), int))[1]
    print(f'{s} | {np.median(d):.0f}, {d[k].mean():.1f} | {(d[k] - p[k]).mean() / 12:.2f} | ' + (f'{100 / w - 1:.2f} ({w} as posted)' if w else 'true: 0.004') + f' | {rule(t, "E").sum() / len(t):.0%}')
