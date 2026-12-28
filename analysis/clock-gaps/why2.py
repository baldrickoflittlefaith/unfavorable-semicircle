"""The whole way of why.py on made pairs whose losses each leave a pause of a full turn.   why2.py > why2.txt"""
from lib import *; rng = np.random.default_rng(6); x, tt = clock('7b'); x = x.astype(np.float32); src = open('analysis/straighten/seven.py').read(); G = dict(globals()); exec(src[src.index('def chain'):src.index('p=np.array(chain')], G); chain = G['chain']
def cost(a, b, t):
    q = np.array(chain(a, b)); i, j = q.T; da, db = np.diff(i) - 1, np.diff(j) - 1; need = np.maximum(da - db, 0); d = np.diff(t); stop = d > 10 * usual(d); ok = np.array([not stop[u:v].any() for u, v in zip(j, j[1:])]); T = t[j[1:]] - t[j[:-1]]
    return *np.linalg.lstsq(np.c_[db + 1, need][ok].astype(float), T[ok], rcond=None)[0], len(q), need.sum()
R = cost(season('7a')[0], x[:600], tt[:600]); print('real: %.1f s for each video, %.1f s for each loss; %d matched, %d losses proved' % R); Q = []
for _ in range(200):
    o = int(rng.integers(600, len(x) - 1071)); u, t = x[o:o + 1071], tt[o:o + 1071]; kb = np.flatnonzero(rng.random(1071) < .56)[:600]; ka = np.flatnonzero(rng.random(410) < .66); Q.append(cost(u[ka], u[kb], t[kb]))
Q = np.array(Q); print('made pairs, middle and middle 95%%: loss %.1f s (%.1f to %.1f); matched %d (%d to %d); losses proved %d (%d to %d); as low as the real cost: %d of 200' % (*np.percentile(Q[:, 1], [50, 2.5, 97.5]), *np.percentile(Q[:, 2], [50, 2.5, 97.5]), *np.percentile(Q[:, 3], [50, 2.5, 97.5]), (Q[:, 1] <= R[1]).sum()))
