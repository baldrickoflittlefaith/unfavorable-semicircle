"""Do REDLOC and DELOCK use the same recording? See CHECKS.txt. Run: python3 -I analysis/families/lock-links/sound.py [first|second half of the control pairs: 0 or 1]"""
import sys; sys.path.insert(0, __file__.rpartition("/")[0])
from common import *
FS, FPS, NB, SEC = 22050, 10, 80, 15; hz = 250 * 2 ** (np.arange(NB + 1) / 24)      # quarter tones, 250 to 2,520 Hz
RATES = np.exp(np.arange(-139, 140) * .01); RATES = RATES[(RATES >= .2499) & (RATES <= 4.001)]


def wave(f, start=0, secs=None):
    b = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-ss", str(start), "-i", f, *(["-t", str(secs)] if secs else []), "-map", "0:a:0", "-ac", "1", "-ar", str(FS), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(b[:len(b) // 4 * 4], np.float32)


def power(x):
    """Loudness per quarter tone, 80 times a second, added up along time."""
    n = 8192; hop = FS / 80; f = np.fft.rfftfreq(n, 1 / FS); win = np.hanning(n).astype(np.float32); m = int((len(x) - n) / hop) + 1; out = []
    lo = np.searchsorted(f, hz[:-1]); hi = np.maximum(np.searchsorted(f, hz[1:]), lo + 1)
    for a in range(0, m, 512):
        i = (np.arange(a, min(m, a + 512)) * hop).astype(int); X = np.abs(np.fft.rfft(np.stack([x[j:j + n] for j in i]) * win, axis=1)) ** 2; c = np.concatenate([np.zeros((len(X), 1)), X.cumsum(1)], 1); out.append((c[:, hi] - c[:, lo]) / (hi - lo))
    return np.concatenate([np.zeros((1, NB)), np.concatenate(out).cumsum(0)])


def features(C, step=1.0):
    """Pitch by time from power(). One row for every step/10 s, so step 2 squeezes the sound to half its length."""
    w = 8 * step; m = int((len(C) - 1) / w); e = np.arange(m + 1) * w; k = np.minimum(e.astype(int), len(C) - 2); E = C[k] + (e - k)[:, None] * (C[k + 1] - C[k]); Y = np.log(np.diff(E, axis=0) / w + 1e-9); w = max(3, int(round(3 * FPS / step)) | 1)
    c = np.concatenate([np.zeros((1, NB)), Y.cumsum(0)]); i = np.arange(len(Y)); a, b = np.maximum(i - w // 2, 0), np.minimum(i + w // 2 + 1, len(Y)); Y = Y - (c[b] - c[a]) / (b - a)[:, None]
    return np.clip(Y / (Y.std(0) + 1e-6), -3, 3)


SH = np.arange(-48, 49); OV = NB - abs(SH); NF = 128


def fft(a, nt): return np.fft.rfft2(a.astype(np.float32), (nt, NF))


class Long:
    """The longer sound, with the transforms every piece needs."""
    def __init__(s, r, most):
        s.r = r; s.nt = 1 << int(np.ceil(np.log2(len(r) + most))); s.R, s.R2 = fft(r, s.nt), fft(r * r, s.nt); s.one = fft(np.ones_like(r), s.nt); s.er = {}


def match(d, L, minpitch=30, need=None):
    """All places of d (time, pitch) over L. Returns score[start, pitch shift]; d must lie inside L, or overlap by `need` rows."""
    nt = L.nt; g = lambda a, b: np.fft.irfft2(a * np.conj(b), (nt, NF))[:, SH % NF]; o = len(d)
    if o not in L.er: L.er[o] = g(L.R2, fft(np.ones_like(d), nt))
    num, er = g(L.R, fft(d, nt)), L.er[o]
    if need is None: c = np.concatenate([[0], (d * d).sum(0).cumsum()]); ed = c[np.minimum(NB, NB - SH)] - c[np.maximum(0, -SH)]
    else: ed = g(L.one, fft(d * d, nt))
    n = num / np.sqrt(np.maximum(er, 1) * np.maximum(ed, 1)) * np.sqrt(OV / NB); n[:, OV < minpitch] = -9
    st = np.arange(len(L.r) - o + 1) if need is None else np.arange(-(o - need), len(L.r) - need + 1); return n[st % nt], st


def compare(dx, rx):
    """dx, rx: sounds. Returns votes, the pieces' own bests and the best of the whole stretch."""
    dF = features(power(dx)); rp = [power(rx), power(rx[::-1])]; pieces = [dF[i * SEC * FPS:(i + 1) * SEC * FPS] for i in range(min(8, len(dF) // (SEC * FPS)))]; best = [(-9,)] * len(pieces); whole = []
    for back in (0, 1):
        for q in RATES:
            r = features(rp[back], q)
            L = Long(r, len(dF))
            if len(r) >= SEC * FPS:
                for i, p in enumerate(pieces):
                    m, st = match(p, L); j = np.unravel_index(m.argmax(), m.shape); best[i] = max(best[i], (float(m[j]), back, float(q), int(j[1]) - 48, float(st[j[0]] / FPS * q)))
            need = 60 * FPS
            if len(r) >= need and len(dF) >= need:
                m, st = match(dF, L, need=need); j = np.unravel_index(m.argmax(), m.shape); whole.append((float(m[j]), back, float(q), int(j[1]) - 48, float(st[j[0]] / FPS * q)))
    whole.sort(reverse=True); votes = []
    for i, a in enumerate(best):
        v = [k for k, b in enumerate(best) if b[1] == a[1] and abs(b[2] / a[2] - 1) <= .02 and abs(b[3] - a[3]) <= 1 and abs(b[4] - a[4] - (k - i) * SEC * a[2]) <= .5 * max(1, a[2]) + .02 * abs(k - i) * SEC * a[2]]
        votes = max(votes, v, key=len)
    return votes, best, whole


def show(name, res):
    v, b, w = res; print(f"{name}: pieces agreeing {len(v)} {v}; whole stretch " + ("score %.3f, %s, speed %.3f, pitch %+.1f semitones, start %.1f s" % (w[0][0], "backwards" if w[0][1] else "forwards", w[0][2], w[0][3] / 2, w[0][4]) if w else "too short"))
    return v, b, w


if __name__ == "__main__":
    half = sys.argv[1] if len(sys.argv) > 1 else ""; dl = wave(find("*DELOCK*"), 40); rd = wave(find("REDLOC*"), 42)
    if half in ("", "0"):
        ff = wave(P + "/sources/community-wiki/docs/REDLOC_homesick.mp4", 1.4, 2.8); rf = wave(find("REDLOC*")); print("Can the method find FFW's cleaned REDLOC clip in REDLOC? (first 2.8 s of it, whole clip as one piece)")
        d = features(power(ff)); top = []; rp = [power(rf), power(rf[::-1])]
        for back in (0, 1):
            for q in np.concatenate([RATES, np.exp(np.arange(139, 300) * .01)]):
                r = features(rp[back], q)
                if len(r) > len(d): m, st = match(d, Long(r, len(d))); j = np.unravel_index(m.argmax(), m.shape); top.append((float(m[j]), back, round(float(q), 3), (int(j[1]) - 48) / 2, round(float(st[j[0]] / FPS * q), 1)))
        print("   score, backwards, speed, semitones, seconds:", sorted(top, reverse=True)[:6])
        v, b, w = show("DELOCK in REDLOC", compare(dl, rd))
        for i, x in enumerate(b): print("   piece %d (DELOCK %d s): score %.3f, %s, speed %.3f, %+.1f semitones, REDLOC %.1f s" % (i, 40 + i * SEC, x[0], "backwards" if x[1] else "forwards", x[2], x[3] / 2, x[4] + 42 if not x[1] else len(rd) / FS - x[4] + 42))
        print("   next best whole-stretch lines:", [tuple(round(y, 3) for y in x) for x in w[1:6]], flush=True)
    s = {}; [s.__setitem__(n, f) for n, f in sources().items() if n not in ("DELOCK", "REDLOC", "RELOCK")]; got = []
    for n, f in s.items():
        x = wave(f, 30, 272)
        if len(x) < 60 * FS: x = wave(f, 0, 272)
        if len(x) >= 60 * FS and (np.abs(x[:len(x) // FS * FS].reshape(-1, FS)).max(1) > .003).sum() >= 60: got.append((n, x))
    jobs = [("DELOCK in " + n, dl, x) for n, x in got] + [("REDLOC in " + n, rd, x) for n, x in got if n in ("RETIO", "LOYAL")]
    for k, (n, a, b) in enumerate(jobs):
        if half in ("", str(k % 2)): show(n, compare(a, b)); sys.stdout.flush()
