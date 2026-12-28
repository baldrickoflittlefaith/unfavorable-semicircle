"""L3: do clips of the original series (one dark dot each) stand frame by frame in a long video? Same place of the dot and same colour, on a line of numbers.
nice PYTHON -B analysis/lost-frames/onedot.py > analysis/lost-frames/onedot.txt   (after harvest.py long)"""
from lib import *
z = np.load("analysis/layout/tab.npz", allow_pickle=True); S, place, col, deep, t = z["season"], z["dy"] * 50 + z["dx"], z["mrgb"].astype(int), z["depth"], z["t"]
def best(pc, cc, pf, cf):
    """fullest band of 20 clips over all speeds of 0.5 to 2.5 clips a frame, both directions; and the middle band"""
    by = {}
    for i, a in enumerate(pc): by.setdefault(int(a), []).append(i)
    I, K = [], []
    for a, i in by.items():
        k = np.nonzero(pf == a)[0]
        if len(k):
            i = np.array(i); ok = (np.abs(cc[i][:, None] - cf[k][None]).max(2) <= 12); x, y = np.nonzero(ok); I.append(i[x]); K.append(k[y])
    if not I: return 0, 0, 0, 0
    I, K = np.concatenate(I), np.concatenate(K); top = (0, 0, 0); mid = []
    if not len(I): return 0, 0, 0, 0
    step = 10 / max(len(pf), 1); step = max(step, .0004)
    for s in np.r_[np.arange(.5, 2.5, step), -np.arange(.5, 2.5, step)]:
        b = np.floor((I - s * K) / 20).astype(int); b -= b.min(); h = np.bincount(b); m = int(h.max()); mid.append(np.median(h[h > 0]))
        if m > top[0]: top = (m, round(float(s), 4), len(I))
    return top[0], top[1], top[2], float(np.median(mid))
def video(n):
    z = np.load(WORK + n + ".npz"); l = z["l"]; j = np.argmin(l, 1); r = np.arange(len(l)); ok = l[r, j] <= -15; w = np.where(ok, z["p"][r, j].astype(int), -1); return w, rgb(z["c"]).astype(int)
i = np.nonzero((S == 17) & (deep >= 15))[0]; i = np.nonzero(S == 17)[0]; k = (38 * np.arange(int(len(i) * 30 / 38)) / 30).astype(int); print("CONTROL that must be found: season 17 played at 38 a second and saved at 30, dots under 15 levels taken out:", best(np.where(deep[i] >= 15, place[i], -2), col[i], np.where(deep[i][k] >= 15, place[i][k], -1), col[i][k]), "(fullest band, clips a frame, pairs, middle band)", flush=True)
names = [n for n in sorted(os.path.basename(f)[:-4] for f in glob.glob(WORK + "*.npz")) if not re.match(r"brill|CAB|MUL|LEE|EL$|RIA|NIL|DEPTH|FMI|N_", n)]
res = []
for n in ["LOCK", "RELOCK"] + [x for x in names if x not in ("LOCK", "RELOCK", "LOCK_mp4") and re.match("BRILL_49999|QUOT|JALV|CRIMP|DIAG|FOLD|GOLDEN|HARVEST|HULL|RAPID|STEM|BRINE_[0-9]+$|SLIM|FEND_[012]$|FOND_[0-7]$|BROTHER_[0-3]$|LOCUS_[014]$|CLEAN|DUAL_[0-9]$|MOTH_[012]$|BROAD_[0-9]$|BREADTH|LOYAL|574016", x)]:
    if n not in names: print(n, "missing"); continue
    pf, cf = video(n); u = np.nonzero(pf >= 0)[0]
    if len(u) < 50: print(n, "fewer than 50 frames with a dark dot"); continue
    for s in sorted(set(S.tolist()) - {99}):     # 99 is BRILL in that table
        i = np.nonzero(S == s)[0]; pc = np.where(deep[i] >= 15, place[i], -2)
        if (pc >= 0).sum() < 40: continue
        a = best(pc, col[i], pf, cf); b = best(np.where(pc >= 0, 2499 - pc, -2), col[i], pf, cf); res.append((a[0], b[0], n, s, a, b))
        if a[0] >= 8 and a[0] > b[0] * 1.5 or n in ("LOCK", "RELOCK") and s in (7, 10, 16, 17): print(n, "season", s, "best", a, "turned", b, flush=True)
print(len(res), "pairs of video and season; fullest band", max(r[0] for r in res), "turned", max(r[1] for r in res)); print("ten highest:", [(r[0], r[1], r[2], r[3]) for r in sorted(res, key=lambda r: -r[0])[:10]])
print("FOUND:", [(r[2], r[3]) for r in res if r[0] >= 10 * max(r[4][3], 1) and r[0] > r[1] * 1.5 and r[0] >= 20] or "none")
