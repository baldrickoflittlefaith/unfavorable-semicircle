"""plant7.py [n] : reads the short texts of CLEAN 2 and CLEAN 0 (line ends given); first made texts of the same shape, coded with Vorbis"""
import lib7; lib7.FLOOR = 7.
from short7 import *
import subprocess, tempfile
from scipy.signal import resample
PAT2 = "x" * 10 + "||" + "x||" * 11 + "x" + "xxx" + "||" * 4 + "xx"; assert len(PAT2) == 59
PAT0 = "x||x||||x||||x||xxxxxx||x||xx||x||xx||x||x||||x||xx||x||x||x||x||x||xx||x||x||xx||||xxxxx||||xxxxx||xxxxx||xxxxx||xxxxxx||x||x||x||x||xxx||xx||"; assert len(PAT0) == 143
def ends(p):
    H = {}; i = 0
    while i < len(p):
        if p[i] == "|": H[i] = 13; H[i+1] = 10; i += 2
        else: i += 1
    return H
def rounds(x, s, n, first): return np.array([grid(x, 1 + s / 200, 200, n, int(f)) for f in first])
def read(x, pat, first, starts, ridge=1e-5):
    n = len(pat); H = ends(pat); b = []
    for s in starts:
        Y = np.mean(rounds(x, s, n, first), 0); q, sd, m = solve(P, Y, held=H, loop=True, ridge=ridge); b.append((m, s, q))
    m, s, q = min(b, key=lambda t: t[0]); one = np.array([solve(P, y, held=H, loop=True, ridge=ridge)[0] for y in rounds(x, s, n, first)[:12]]); return q, m, s, one
def make(text, tmp):
    """bytes -> pulse 1 (8 places a value) -> 44100 a second -> cut off -> Vorbis -> back"""
    v = np.r_[np.full(200 + LAG, 128.), text, np.full(200 + LAG, 128.)]; w = (np.c_[rows(v), np.ones(len(v) - 2 * LAG)] @ P.T).reshape(-1) - 128; n = int(round(len(w) * 220.5 / 8)); y = np.maximum(resample(w, n), -128.8) / 128
    f = tempfile.mktemp(suffix=".webm", dir=tmp); subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-f", "f32le", "-ar", "44100", "-ac", "2", "-i", "-", "-c:a", "libvorbis", "-q:a", "4", f], input=np.repeat(y.astype("<f4"), 2).tobytes(), check=True)
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-af", "pan=mono|c0=c0", "-f", "f32le", "-"], capture_output=True).stdout; os.remove(f); return np.frombuffer(r, "<f4").astype(float) * 128
def bed(pat, nround, k, rng, tmp):
    H = ends(pat); D = []
    for _ in range(k):
        t = np.array([H.get(i, 0) for i in range(len(pat))], float); fr = [i for i in range(len(pat)) if i not in H]; word = [i for i in fr if len(pat[:i].split("|")[-1]) + len(pat[i:].split("|")[0]) >= 5 and (pat is PAT2 or i > 80)]
        for i in fr: t[i] = rng.integers(97, 123) if i in word else rng.integers(48, 58)
        x = make(np.tile(t, nround), tmp); q, m, s, one = read(x, pat, [(m_ * len(pat)) for m_ in range(1, nround - 1)], np.arange(-.02, .021, .01), ridge=1e-5) if False else read(np.r_[np.zeros(0), x[int(200 * 220.5) - 44100:]], pat, [m_ * len(pat) for m_ in range(1, nround - 1)], np.arange(-.02, .021, .01)); D += [(i in word, t[i], q[i], m) for i in fr]
    return np.array(D, float)
def show(q, pat): H = ends(pat); return " ".join("%.1f" % q[i] if i not in H else ("|" if H[i] == 13 else "") for i in range(len(pat))).replace("|  ", "| ")
if __name__ == "__main__":
    rng = np.random.default_rng(77); k = int(sys.argv[1]) if len(sys.argv) > 1 else 40
    for nm, pat, nr in (("CLEAN 2's shape", PAT2, 26), ("CLEAN 0's shape", PAT0, 6)):
        D = bed(pat, nr, k, rng, TMP)
        for c, w in (("letters", D[:, 0] == 1), ("digits", D[:, 0] == 0)):
            d = (D[:, 2] - D[:, 1])[w]; near = abs(D[w, 2] - np.round(D[w, 2])) < .35; print("PLANTED %s, %s: %d, rounded right %.3f, RMS %.2f; within 0.35 of a whole number %.2f, of these right %.3f | misfit %.2f" % (nm, c, len(d), (abs(d) < .5).mean(), np.sqrt((d**2).mean()), near.mean(), (abs(d) < .5)[near].mean(), D[:, 3].mean()), flush=True)
