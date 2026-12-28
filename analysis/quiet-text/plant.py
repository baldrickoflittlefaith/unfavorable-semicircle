"""plant.py : English of our own choosing laid into real soundtracks, compressed again, and searched by the survey's own steps. States reach only."""
import sys, json, tempfile, os, pathlib, subprocess, numpy as np, core, survey; from core import *; tri(); P = survey.P; SR = 44100; core.OP, core.STAGES = 6.3*3/(2*np.pi), 1      # this computer's newer libopus has one stage (quot_read.py)
_o = open("/usr/lib/go/src/testdata/Isaac.Newton-Opticks.txt", encoding="utf-8", errors="replace").read(); TXT = " ".join(_o[len(_o)*3//4+5000:].split())
def wave(t, R, f=.95, bits16=False):
    b = np.frombuffer(t.encode("latin1", "replace"), np.uint8).astype(float)
    if bits16: b = np.stack([b, 0*b], 1).ravel(); R = 2*R
    c = np.concatenate([np.zeros(8), (b-128)/128, np.zeros(8)]); L = len(c); M = int(round(L*SR/R)); F = np.fft.rfft(c); G = np.zeros(M//2+1, complex); k = min(int(f*L/2), M//2); G[:k] = F[:k]; return np.fft.irfft(G, M)*M/L, 8/R
def code(x, kind, rate, tmp):
    """compress and decode again: libopus or libvorbis (as YouTube's WebM) or aac"""
    e = {"opus": ["-c:a", "libopus", "-f", "webm"], "vorbis": ["-c:a", "libvorbis", "-f", "webm"], "aac": ["-c:a", "aac", "-f", "mp4"]}[kind]; f = os.path.join(tmp, "x."+e[3]); ch = x.shape[0]
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", str(ch), "-i", "-", "-b:a", rate]+e+[f], input=x.T.astype("<f4").tobytes(), check=True); return audio(f, ch, SR)
def right(got, want):
    """largest share of letters of GOT that agree with WANT at one shift"""
    g = np.frombuffer(got.replace("\\n", "\n").encode("latin1", "replace"), np.uint8); w = np.frombuffer(want.encode("latin1", "replace"), np.uint8); best = 0
    for s in range(-len(g)+8, len(w)-8):
        a = max(0, s); b = min(len(w), s+len(g)); best = max(best, (w[a:b] == g[a-s:b-s]).sum()/len(g))
    return best
def run(got, want):
    """best shift, then the longest stretch of GOT in which 80% of the characters are right"""
    g = np.frombuffer(got.replace("\\n", "\n").encode("latin1", "replace"), np.uint8); w = np.frombuffer(want.encode("latin1", "replace"), np.uint8); best = (0, 0, 0)
    for s in range(-len(g)+15, len(w)-15):
        a = max(0, s); b = min(len(w), s+len(g)); e = (w[a:b] == g[a-s:b-s]); n = e.sum()
        if n > best[1]:
            c = np.r_[0, np.cumsum(e)]; L = 0
            for n_ in range(15, len(e)+1):
                if (c[n_:]-c[:-n_]).max() >= .8*n_: L = n_
            best = (L, int(n), len(e))
    return best
def share(t): g = [t[i:i+5] for i in range(len(t)-4)]; return len(set(g))/max(1, len(g))
def trial(bg, R, level, length, kind, seed, how="both", bits16=False, drift=0., cut=0., rate="128k"):
    """bg: channels x 32 s. Text of LENGTH characters at LEVEL (dB under full scale, spread of its letters) laid over bg, compressed, searched as in the survey. The answer: the best window at the true rate."""
    g = np.random.default_rng(seed); n = bg.shape[1]; length = min(length, int(R*28)); a = int(g.integers(0, len(TXT)-min(length, len(TXT)-2)-1)); t = (TXT+" "+TXT*4)[a:a+length]; w, lead = wave(t, R, bits16=bits16); w = w/(np.frombuffer(t.encode("latin1", "replace"), np.uint8)/128.).std()*10**(level/20)
    if drift: k = np.arange(len(w))/len(w); w = np.interp((k+drift*(k*k-k))*len(w), np.arange(len(w)), w)      # the rate runs from (1-drift) to (1+drift) of R
    s = int(g.integers(0, max(1, n-len(w)))); w = w[:n-s]; add = np.zeros(n); add[s:s+len(w)] = w
    if cut:
        F = np.fft.rfft(add); f = np.arange(len(F))*SR/n; F *= (f/cut)**2/np.sqrt(1+(f/cut)**4); add = np.fft.irfft(F, n)
    x = np.array(bg, float)
    if how == "S" and len(x) == 2: x[0] += add; x[1] -= add
    elif how == "R" and len(x) == 2: x[1] += add
    else: x += add
    x = np.clip(x, -1, 1)
    with tempfile.TemporaryDirectory(dir=os.environ.get("QT_TMP")) as d: y = code(x, kind, rate, d)[:, :n]
    survey.OPUS.discard("p"); survey.OPUS.update(["p"] if kind == "opus" else []); items = [("p", s_, 0, z-z.mean()) for s_, z in survey.sides(y, False).items() if np.abs(z).max() > 1e-9]
    f = tempfile.TemporaryFile("w+"); survey.batch(items, f); f.seek(0); C = [dict(q, side=z["side"]) for z in map(json.loads, f) for q in z["c"] if "fwd" in q]; tol = .015+drift
    T_ = [q for q in C if abs(q["R"]/R-1) < tol]; out = dict(n=len(T_))
    if not T_: return dict(out, g=0., err=99., run=0)
    b = max(T_, key=lambda q: (q["fwd"]-q["back"])*share(q["text"])-50*(q["sg"] > 3)); X = undo(torch.tensor(np.stack([np.pad(i[3], (0, survey.BL*SR-len(i[3]))) for i in items if i[1] == b["side"]]), device=dev, dtype=torch.float32), SR, torch.tensor([kind == "opus"], device=dev))[0]
    r = read(X, SR, b["R"], max(b["t"], 0), b["sign"], max(24, b["n"])); L = max((run(q, t) for q in (r["text"], b["text"])), key=lambda v: v[0])
    return dict(out, g=round((b["fwd"]-b["back"])*share(b["text"]), 1), err=round(b["sg"], 2), run=L[0], right="%d/%d" % L[1:], R=round(b["R"], 2), side=b["side"], text=r["text"][:50])
