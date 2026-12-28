"""A network that learns one sound from a stretch where it plays alone, and then says at every place where the sum is 0 whether that sound is up or down."""
import subprocess, numpy as np, torch, torch.nn as nn
from scipy.signal import correlate
S, Q = 44100, 8; a = .475; torch.set_num_threads(1)     # one answer for each 8 samples
FAMILY = lambda n: "love" if n.startswith("love") else "jalv" if n.startswith("jalv") else "y" if n[0] == "y" else "holdout" if n == "holdout" else n
def store(x, W, tag):               # as the videos are: MP3, then Opus in a WebM file
    r = lambda c, i=None: subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y"] + c, stdin=subprocess.DEVNULL if i is None else None, input=i, capture_output=True, check=True).stdout
    c = ["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(S), "-ac", "1", "-i", "-", "-c:a", "libmp3lame", "-b:a", "128k", f"{W}/{tag}.mp3"]; subprocess.run(c, input=x.astype("<f4").tobytes(), check=True, capture_output=True)
    r(["-i", f"{W}/{tag}.mp3", "-c:a", "libopus", "-b:a", "96k", f"{W}/{tag}.webm"]); y = np.frombuffer(r(["-i", f"{W}/{tag}.webm", "-ar", str(S), "-f", "f32le", "-"]), "<f4").astype("f8")
    n = min(len(x), len(y), S * 20); c = correlate(y[:n], x[:n], "full", "fft"); k = int(c.argmax()) - n + 1; y = y[k:] if k > 0 else np.r_[np.zeros(-k), y]; return np.r_[y, np.zeros(max(0, len(x) - len(y)))][:len(x)], k
class Net(nn.Module):
    def __init__(s, c=48, d=(1, 2, 4, 8, 16, 32, 64, 1, 2, 4, 8, 16, 32, 64)):
        super().__init__(); s.i = nn.Sequential(nn.Conv1d(3, 32, 9, 2, 4), nn.ReLU(), nn.Conv1d(32, c, 9, 4, 4), nn.ReLU()); s.b = nn.ModuleList(nn.Sequential(nn.Conv1d(c, c, 3, padding=k, dilation=k), nn.GroupNorm(1, c), nn.ReLU(), nn.Dropout(.1), nn.Conv1d(c, c, 1)) for k in d); s.o = nn.Conv1d(c, 1, 1)
    def forward(s, x):              # the wave itself, its closeness to 0, and its slope
        z = torch.stack([x, torch.exp(-(x / .1) ** 2), 4 * torch.diff(x, prepend=x[:, :1])], 1); z = s.i(z)
        for b in s.b: z = z + b(z)
        return s.o(z)[:, 0]
def truth(z): z = z[..., Q // 2::Q]; return np.where(np.abs(z) > .8, np.sign(z), 0)
def batch(rng, T, n, L):           # T: tapes, each (sum as stored, sound A, sound B)
    X, Y, M = [], [], []
    for _ in range(n):
        x, t, u = T[rng.integers(len(T))]; i = Q * rng.integers((len(x) - L) // Q); k = slice(i // Q, (i + L) // Q); t, u = t[k].astype("f4"), u[k].astype("f4"); X.append(x[i:i + L]); Y.append(t > 0); M.append((t * u == -1) + .1 * (t * u == 1))
    f = lambda v: torch.tensor(np.array(v), dtype=torch.float32); return f(X), f(Y), f(M)
def train(net, T, steps, rng, L=16384, n=8, lr=2e-3, log=None):
    o = torch.optim.AdamW(net.parameters(), lr, weight_decay=1e-2); sch = torch.optim.lr_scheduler.OneCycleLR(o, lr, total_steps=steps, pct_start=.1); r = []; net.train()
    for k in range(steps):
        x, y, m = batch(rng, T, n, L); l = (nn.functional.binary_cross_entropy_with_logits(net(x), y, reduction="none") * m).sum() / m.sum().clamp(min=1); o.zero_grad(); l.backward(); nn.utils.clip_grad_norm_(net.parameters(), 1.); o.step(); sch.step(); r.append(float(l.detach()))
        if log and (k + 1) % log == 0: print("    step %d  loss %.3f" % (k + 1, np.mean(r[-log:])), flush=True)
    net.eval(); return net
def say(net, x, L=Q * 27500):           # answers for the whole sum, A keeps its own side
    o = []; pad = 4096
    with torch.no_grad():
        for i in range(0, len(x), L):
            s = max(0, i - pad); q = torch.tensor(x[s:i + L + pad][None], dtype=torch.float32); y = net(q)[0].numpy(); o.append(y[(i - s) // Q:(i - s) // Q + len(x[i:i + L]) // Q])
    return np.concatenate(o)
def zero_runs(x):                   # stretches at 0, in frames of 8 samples
    z = np.abs(x[Q // 2::Q]) < .15; e = np.flatnonzero(np.diff(np.r_[0, z.astype(int), 0])); return [(p, q) for p, q in zip(e[::2], e[1::2]) if q - p >= 2]
def choices(x, y, ta, tb):          # each change into or out of a stretch at 0: did sound A change there, or B?
    h = np.abs(x[Q // 2::Q]); side = np.sign(x[Q // 2::Q]) * (h > .7); R = []
    for p, q in zero_runs(x):
        w = min(6, q - p)
        for lo, hi, out in ((p, p + w, range(p - 1, max(p - 9, -1), -1)), (q - w, q, range(q, min(q + 8, len(side))))):
            u = next((side[k] for k in out if side[k]), 0); t = ta[lo:hi].sum(); v = tb[lo:hi].sum()
            if not u or not t or t * v >= 0: continue
            up = 1 if y[lo:hi].mean() > 0 else -1; R.append((up != u, np.sign(t) != u, abs(float(y[lo:hi].mean()))))     # (A named, A true, sureness)
    return np.array(R, float)
def score(R): ok = R[:, 0] == R[:, 1]; s = R[:, 1].mean(); return ok.mean(), max(s, 1 - s), len(R)
