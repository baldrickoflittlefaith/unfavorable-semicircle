"""Made films. python -B films.py RAR WORK FORM SHARE NUMBER : FORM alone, times or none. Adds one line a film to films.tsv; films already there are skipped. Marks: CHECKS.txt."""
from lib2 import *; from scipy.ndimage import correlate; import time, zlib
form, v, num = sys.argv[3], float(sys.argv[4]), int(sys.argv[5]); T = H + "/films.tsv"; done = {tuple(l.split("\t")[:3]) for l in open(T)} if os.path.exists(T) else set()
if not done: open(T, "w").write("form\tshare\tfilm\tplanted\t" + "\t".join(f"{c}_{q}" for c in ("webm", "mp4") for q in ("E", "wrong_max", "named", "near")) + "\tcopies_agree\tfound\tform_right\n")
ker, WAY = h.reshape(7, 7), ("fixed", "running"); at = lambda a, q: lay(a, (p[0], p[1], p[2], p[3] + q[0] / p[0], p[4] + q[1] / p[1]), n=56)
s = np.zeros((362, 2)); s[ix] = z["WebM_s"]; s[ix + 1] = z["WebM_s"]; Q = z["WebM_Q"]; rms = np.mean([clean(r[keep]).std() for r in z["WebM_R"]])
R = z["WebM_M"] - Q; R = R - R.mean((1, 2))[:, None, None]; TI = np.zeros((len(R), 39, 39)); n = np.zeros((39, 39)); yy_, xx_ = np.mgrid[2:48, 2:48]; [np.add.at(TI[i], (yy_ % 39, xx_ % 39), R[i, 2:48, 2:48]) for i in range(len(R))]; np.add.at(n, (yy_ % 39, xx_ % 39), 1); TI /= n        # the real rest of each frame as a tile
GREY = np.array([.299, .587, .114]); L, still, path = z["L"], z["still"], z["path"]; FY, FX = np.mgrid[:100, :100]
def layer(i, f): dy, dx = path[i + 1]; a = L[((np.floor((FY - dy * 2.89 + 2.175) / 2.9).astype(int) + 60) % 160) * 160 + (np.floor((FX - dx * 2.89) / 2.9).astype(int) + 90) % 160]; return (a * still if f else a) @ GREY
base = np.array([np.interp(correlate(at(e, q), ker)[3:53, 3:53] + z["c0"], z["kx"], z["ky"]) for q in s])
def coded(V, args, ext, size, key):
    "compressed at the setting that gives the wanted size (found once), and back"
    f = f"{W}/film.{ext}"; cache = f"{W}/setting-{key}"; b = np.clip(np.round(V), 0, 255).astype(np.uint8).tobytes()
    def go(q): subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", "50x50", "-r", "30", "-i", "-", "-pix_fmt", "yuv420p", "-threads", "1"] + [a.replace("Q", str(q)) for a in args] + [f], input=b, check=True); return os.path.getsize(f)
    if os.path.exists(cache): go(int(open(cache).read()))
    else:
        o = min((abs(go(q) - size), q) for q in range(4, 50, 2)); open(cache, "w").write(str(o[1])); z_ = go(o[1]); open(H + "/films-setting.txt", "a").write(f"{key}: setting {o[1]}, {z_} bytes, wanted {size}\n")
    return frames(f).astype("f4")
for j in range(num):
    if (form, f"{v:g}", str(j)) in done: continue
    t0 = time.time(); rng = np.random.default_rng([zlib.crc32(form.encode()), int(v * 100), j]); f = int(form == "times"); way, i = j % 2, int(rng.integers(0, 86)); V = base.copy(); a, b = rng.integers(4, 36, 2)
    fill = np.roll(TI, (a, b), (1, 2))[:, (np.arange(56) - 3) % 39][:, :, (np.arange(56) - 3) % 39]; k = np.mean([clean(fill[q].mean(0)[3:53, 3:53][keep]).std() for q in (first, ~first)]); fill = fill * rms / k; ff = np.zeros((362, 56, 56)); ff[ix] = fill; ff[ix + 1] = fill
    sh = np.array([shift(m, -q, order=1, mode="nearest")[3:53, 3:53] for m, q in zip(ff, s)]); vv = 0 if form == "none" else v; V += (1 - vv) ** .5 * sh
    if vv:
        P = {}
        for t in range(362):
            u = min(i + t // 60, 85) if way else i
            if u not in P: lay_ = layer(u, f); P[u] = (lay_ - lay_.mean(), vv ** .5 * rms / C[0, f, u].std())
            V[t] += P[u][1] * correlate(at(P[u][0], s[t]), ker)[3:53, 3:53]
    V[132:165] = 130; res = []
    for args, ext, size, key in ((["-c:v", "libvpx", "-b:v", "5M", "-qmin", "Q", "-qmax", "Q"], "webm", 36535, f"vp8-{form}-{v:g}"), (["-c:v", "libx264", "-crf", "Q"], "mp4", 134851, "h264")):
        def rest_at(): F = coded(V, args, ext, size, key)[ix]; A, sl = slides(F); return rests(apply(F, sl))
        if ext == "mp4" and not os.path.exists(f"{W}/setting-{key}"):                    # change 1: the setting at which the two copies' rests are as alike as UPRIGHT's (0.896, average of the halves)
            for q in range(4, 50, 3):
                open(f"{W}/setting-{key}", "w").write(str(q)); r = rest_at(); m = np.mean([co(clean(x), clean(y)) for x, y in zip(r, webm)]); open(H + "/films-setting.txt", "a").write(f"{key}: crf {q}, copies' rests alike {m:.3f}, {os.path.getsize(W + '/film.mp4')} bytes\n")
                if m <= .896: break
        else: r = rest_at()
        webm = r if ext == "webm" else webm; res.append(search(*r))
    pl = (f, way, i); nm = lambda u: f"{('alone', 'times')[u[0]]} {WAY[u[1]]} {u[2] + 1}"; near = [same(r[1], pl) for r in res]; ag = same(res[0][1], res[1][1]); hit = all(r[0][0] > r[0][1:].max() for r in res) and ag
    row = [form, f"{v:g}", j, nm(pl) if vv else "-"]
    for r, q in zip(res, near): row += [f"{r[0][0]:.3f}", f"{r[0][1:].max():.3f}", nm(r[1]), int(q) if vv else "-"]
    open(T, "a").write("\t".join(map(str, row + [int(ag), int(hit), int(all(r[1][0] == f for r in res)) if vv else "-"])) + "\n"); print(row, int(ag), int(hit), f"{time.time() - t0:.0f} s", flush=True)
