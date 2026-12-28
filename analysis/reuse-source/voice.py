"""voice.py TWITTER_VERSIONS.tsv TWITTER_FOLDER WORK [controls]: whose compression errors do the Twitter voice clips carry? Run from the project folder.
Lines up every version of each letter (one delay, one loudness), then compares errors: own(V; P, Q) = mean (V-P)(V-Q), as a share of the letter's sound."""
import sys, csv, os, subprocess, collections as C, numpy as np
from scipy.optimize import least_squares
from scipy.signal import butter, sosfiltfilt
R = 44100; AL = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"; TSV, TW, W = sys.argv[1:4]; CON = "controls" in sys.argv
def dec(p): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", p, "-map", "0:a:0", "-ac", "1", "-ar", str(R), "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32).astype(float)
def aac(x, rate, pad, tag):
    "through ffmpeg's AAC, starting pad samples later, so that errors are its own"
    p = f"{W}/{tag}.m4a"; y = np.r_[np.zeros(pad), x, np.zeros(3000)].astype(np.float32)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", "-", "-c:a", "aac", "-b:a", rate, p], input=y.tobytes(), check=True); return dec(p)
def fmt(p): c, r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=codec_name,bit_rate", "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().split(",")[:2]; return "op" if c == "opus" else str(round(int(r)/1000))
pub = C.defaultdict(dict); V = list(csv.DictReader(open("analysis/videos.csv", encoding="utf-8"))); cnt = C.Counter((v["series"], v["char"], v["audio_md5"]) for v in V)
for v in V:
    k = v["series"], v["char"], v["audio_md5"]
    if v["char"] in AL and v["char"] and cnt[k] > 20 and k[2] not in {q[0] for q in pub[v["char"]].values()}:
        p = "archive-org/first-channel-clips/"+("original/" if k[0] == "unnamed" else "brill/")+v["path"].split("/")[-1]
        pub[v["char"]].setdefault(("U" if k[0] == "unnamed" else "B")+fmt(p), (k[2], p))
for l in open(TSV):
    s, c, m, n, p = l.rstrip("\n").split("\t")
    if s in ("EL", "POINT"): pub[c]["T" if s == "EL" else "P"] = (m, os.path.join(TW, p))
def shift(x, d): n = len(x); return np.fft.irfft(np.fft.rfft(x)*np.exp(-2j*np.pi*np.fft.rfftfreq(n)*d), n)
def lineup(ref, x, bp, a, b):
    "x moved and scaled to fit ref between a and b"
    n = 1 << (len(ref)+len(x)).bit_length(); c = np.fft.irfft(np.fft.rfft(sosfiltfilt(bp, ref), n)*np.conj(np.fft.rfft(sosfiltfilt(bp, x), n)), n); k = int(abs(c).argmax()); k -= n if k > n//2 else 0
    y = np.zeros(len(ref)); i0, i1 = max(0, k), min(len(ref), k+len(x)); y[i0:i1] = x[i0-k:i1-k]; r = sosfiltfilt(bp, ref)[a:b]
    def f(d): z = sosfiltfilt(bp, shift(y, d[0]))[a:b]; return r-z*(r@z)/(z@z)
    d = least_squares(f, [0.], diff_step=.01).x[0]; z = shift(y, d); q = sosfiltfilt(bp, z)[a:b]; return z*(r@q)/(q@q), k+d
BA = {"90-1700 Hz": (90, 1700), "4900-12900 Hz": (4900, 12900)}; res = {b: [] for b in BA}; names = None; lags = C.defaultdict(list)
for c in AL:
    F = pub[c]; S = {k: dec(p) for k, (m, p) in F.items()}; ref = S["U190"]; low = butter(4, (90, 1700), "band", fs=R, output="sos")
    e = np.array([np.sqrt((ref[i:i+441]**2).mean()) for i in range(0, len(ref)-441, 441)]); nz = np.flatnonzero(e > 1e-4); a, b = nz[0]*441+2205, nz[-1]*441-2205
    L = {}
    for k in S: L[k], g = lineup(ref, S[k], low, a, b); lags[k].append(g)
    if CON:
        O = np.mean([L["U190"], L["B72"], L["B94"]], 0); cut = O[max(0, a-4000):b+4000]
        N = {"T": aac(L["U190"][max(0, a-4000):b+4000], "64k", 811, "k1"), "T0": aac(cut, "64k", 811, "k2"), "P0": aac(cut, "32k", 290, "k2p"), "U0": aac(cut, "128k", 100, "u0"), "U0b": aac(cut, "72k", 499, "u0b"), "B0": aac(cut, "72k", 333, "b0")}
        N["Tw"] = aac(aac(cut, "72k", 607, "w"), "64k", 811, "k3"); N["Pw"] = aac(aac(cut, "72k", 607, "w"), "32k", 290, "k3p")
        N["cU"] = aac(cut, "192k", 150, "cu"); N["cU2"] = aac(cut, "96k", 150, "cu2")
        for q, y in (("", N["cU"]), ("0", cut)): m = aac(y, "48k", 607, "m"); N["cT"+q] = aac(m, "64k", 811, "ct"); N["cP"+q] = aac(m, "32k", 290, "cp")
        for k, x in N.items(): L["k"+k], g = lineup(ref, x, low, a, b)
    names = names or sorted(L); assert set(names) <= set(L), (c, sorted(L))
    np.savez(f"{W}/line_{c}.npz", **{k: L[k][a:b].astype(np.float32) for k in L})
    for bn, (lo, hi) in BA.items():
        bp = butter(6, (lo, hi), "band", fs=R, output="sos"); M = np.array([sosfiltfilt(bp, L[k])[a:b] for k in names])
        if lo > 2000: M = M*np.array([(M[names.index("U190")]@m)/(m@m) for m in M])[:, None]      # own loudness for the high band
        res[bn].append(M@M.T/(M[names.index("U190")]@M[names.index("U190")]))
np.savez(f"{W}/voice{'_controls' if CON else ''}.npz", names=names, **{"b%d" % i: np.array(res[b]) for i, b in enumerate(BA)}, lags=np.array([lags[k] for k in sorted(lags)]))
print(names); print("lags, middle and spread:", {k: (round(float(np.median(v)), 2), round(float(np.ptp(v)), 2)) for k, v in lags.items()})
