"""UPRIGHT less DELOCK. python -B upright.py RAR WORK ; marks: CHECKS.txt, test 1. Writes upright.txt by redirection and WORK/upright.npz."""
import sys; from lib import *
RAR, W = sys.argv[1:3]; FS = {"WebM": one("*UPRIGHT*"), "MP4": glob.glob(RAR + "/*UPRIGHT.mp4")[0]}
D = frames(one("*DELOCK*")).astype("f4"); d = D.mean(0); ix = np.r_[0:128:2, 170:362:2]; first = ix < 128


def study(F, name, p=None, say=True):
    A, s = slides(F); M = apply(F, s); H = [M[first].mean(0), M[~first].mean(0)]; p, r = place(A, d) if p is None else (p, 0); X = taps(d, p); Q = fit(A, X); R = A - Q[2]
    hq = [fit(h, X)[2] for h in H]; hr = [h - q for h, q in zip(H, hq)]; c = np.polyfit(H[0].ravel(), H[1].ravel(), 1); ceil = share(H[1], np.polyval(c, H[0])); inside, out = slid(*hr); dn, ac = itself(R)
    if say:
        print(f"{name}: slides {np.sqrt((s ** 2).mean()):.2f} px rms; place: size {p[0]:.4f} down {p[1]:.4f} across, turn {p[2]:.2f} degrees, middle on row {p[3] % 100:.1f} column {p[4] % 100:.1f}; plain likeness {co(lay(d, p), A):.3f}")
        print(f"   explained: plain {share(A, Q[0]):.3f}, with filter {share(A, Q[1]):.3f}, with filter and curve {share(A, Q[2]):.3f} | ceiling (first half on second) {ceil:.3f}, their likeness {co(*H):.3f}")
        print(f"   remainder: spread {R.std():.1f} levels of {A.std():.1f}; halves agree {inside:.3f}, best slid {out:.3f}; itself 39 down {dn[39]:.3f} (best {max(dn, key=dn.get)}: {max(dn.values()):.3f}), 39 across {ac[39]:.3f} (best {max(ac, key=ac.get)}: {max(ac.values()):.3f}); next best not 38 to 40: {max(v for k, v in dn.items() if abs(k - 39) > 1):.3f}, {max(v for k, v in ac.items() if abs(k - 39) > 1):.3f}", flush=True)
    return dict(A=A, s=s, p=np.array(p), Q=Q, R=R, H=np.array(H), hr=np.array(hr), X=X, un=1 - share(A, Q[2]))


def packed(V, size, name):
    "V as VP8 of the wanted size in bytes, and back"
    f = f"{W}/{name}.webm"; lo, hi = 4, 63
    for _ in range(7):
        q = (lo + hi) // 2; subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "gray", "-s", "50x50", "-r", "30", "-i", "-", "-pix_fmt", "yuv420p", "-c:v", "libvpx", "-threads", "1", "-b:v", "5M", "-qmin", str(q), "-qmax", str(q), f], input=np.clip(np.round(V), 0, 255).astype(np.uint8).tobytes())
        z = os.path.getsize(f); lo, hi = (q + 1, hi) if z > size else (lo, q)
        if lo >= hi: break
    print(f"   packed with quantiser {q}: {z} bytes, wanted {size}"); return frames(f).astype("f4")


if __name__ == "__main__":
    O = {}
    for n, f in FS.items(): O[n] = study(frames(f)[ix].astype("f4"), n, O["WebM"]["p"] if O else None)
    a, b = O["WebM"], O["MP4"]; print(f"the two copies: averages {co(a['A'], b['A']):.3f}, remainders {co(a['R'], b['R']):.3f}")
    y = a["A"].ravel(); h, c = ridge(a["X"], y); k = rising(a["X"] @ h + c, y); print("filter 7 x 7, whole picture, x100:"); print(np.round(h.reshape(7, 7) * 100).astype(int))
    size = int(subprocess.run(f"ffprobe -v error -select_streams v:0 -show_entries packet=size -of csv=p=0 '{FS['WebM']}'", shell=True, capture_output=True, text=True).stdout.replace(",", "").split().__iter__().__class__ and sum(int(x) for x in subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "packet=size", "-of", "csv=p=0", FS["WebM"]], capture_output=True, text=True).stdout.replace(",", " ").split()))
    # plants: the tile, larger than the frame so that slides bring in true edges
    big = 58; Xb = np.stack([lay(d, tuple(a["p"]), n=big + 6)[3 + i:3 + i + big, 3 + j:3 + j + big].ravel() for i in range(-3, 4) for j in range(-3, 4)], 1); base = k(Xb @ h + c).reshape(big, big)
    full = np.zeros((362, 2)); full[ix] = a["s"]; full[ix[ix + 1 < 362] + 1] = a["s"][ix + 1 < 362]
    def plant(extra, name):
        V = np.array([shift(base + extra, -q, order=1, mode="nearest")[4:54, 4:54] for q in full]); V[132:165] = 130; return study(packed(V, size, name)[ix], name, a["p"])
    n0 = plant(0, "plant, DELOCK alone"); print(f"MARK 1: unexplained {a['un']:.3f} (WebM), {b['un']:.3f} (MP4), plant {n0['un']:.3f}: {a['un'] / n0['un']:.1f} times")
    for q, st in (("*HULL.mp4", 1), ("*RETIO.mp4", 1), ("LAN", 1), ("*HULL.mp4", .5), ("*HULL.mp4", .25)):
        f = glob.glob(f"{P}/archive-org/unfavorable-semicircle-archive/extracted/*/Second YouTube/*LANYARD.mp4")[0] if q == "LAN" else glob.glob(f"{RAR}/{q}")[0]; e = np.rot90(frames(f)[100:400:3].astype(float).mean(0)); e = e - gaussian_filter(e, 6 * len(e) / 50)
        z = np.linspace(0, len(e) - 1, 39); t = map_coordinates(e, np.meshgrid(z, z, indexing="ij"), order=1); t = (t - t.mean()) / t.std() * a["R"].std() * st; pl = plant(np.tile(t, (2, 2))[:big, :big], f"plant, hidden {q.strip('*').split('.')[0]} x {st}"); print(f"   likeness of its remainder with the hidden picture: {co(pl['R'], np.tile(t, (2, 2))[4:54, 4:54]):.3f}")
    np.savez(W + "/upright.npz", **{f"{n}_{k}": v for n, o in O.items() for k, v in o.items()}, plant_R=n0["R"], plant_A=n0["A"], h=h, c=c)
