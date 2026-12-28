"""Shared: reading sound, the wave test (W) and the shape test (F), on the graphics card. numpy, torch, ffmpeg."""
import subprocess, pathlib, numpy as np, torch
P = pathlib.Path(__file__).resolve().parents[2]; R = 8000; HOP = 400; WIN = 768; NF = 4096; D = torch.device("cuda")
torch.cuda.set_per_process_memory_fraction(.22)                    # 3.5 of 16 GB
TW = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/♐574016.mp4"
def dec(f, t0=0, dur=None, ch=2, rate=R):
    c = ["nice", "ffmpeg", "-nostdin", "-v", "error", "-threads", "1"] + (["-ss", str(t0)] if t0 else []) + ["-i", str(P/f)] + (["-t", str(dur)] if dur else [])
    b = subprocess.run(c + ["-map", "0:a:0", "-ac" , str(ch), "-ar", str(rate), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(b, np.float32).reshape(-1, ch).T.copy()
def stream(f, ch, n, over):
    """blocks (ch, n) of 8 kHz sound that overlap by `over`; yields (start sample, block)"""
    p = subprocess.Popen(["nice", "ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(P/f), "-map", "0:a:0", "-ar", str(R), "-f", "f32le", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    tail = np.zeros((0, ch), np.float32); pos = 0
    while True:
        b = p.stdout.read((n - len(tail)) * 4 * ch); new = np.frombuffer(b[:len(b)//(4*ch)*4*ch], np.float32).reshape(-1, ch)
        if not len(new): break
        z = np.concatenate([tail, new]); full = len(z) == n
        yield pos, (z if full else np.pad(z, ((0, n - len(z)), (0, 0)))).T
        if not full: break
        tail = z[n - over:]; pos += n - over
    p.stdout.close(); p.wait()
def sounds(a=.13, b=2.21):
    return np.stack([dec(f"analysis/depth/sounds/{i:03d}.flac", ch=1)[0, int(a*R):int(b*R)] for i in range(1, 101)])
# ---- W
def band4k(x):
    """(…, n) at 8 kHz -> 4 kHz, 250 to 1,700 Hz, by one transform over the block"""
    n = x.shape[-1]; X = torch.fft.rfft(x); f = torch.arange(X.shape[-1], device=D) * R / n
    g = torch.sigmoid((f - 250) / 8) * torch.sigmoid((1700 - f) / 20); return torch.fft.irfft((X * g)[..., :n//4 + 1], n//2) / 2
def wave_scores(T, x):
    """T (k, L) unit-norm zero-mean, x (c, n): |correlation| maxima over time -> value (k, c), place in samples of 4 kHz"""
    n = x.shape[-1]; L = T.shape[-1]; X = torch.fft.rfft(x, n); c2 = torch.cumsum(torch.nn.functional.pad(x.double()**2, (1, 0)), -1); e = c2[:, L:] - c2[:, :-L]
    ok = e > L * (1e-4)**2; e = torch.sqrt(e.clamp(min=1e-12)).float(); V = []; I = []
    for k in range(0, len(T), 10):
        r = torch.fft.irfft(X[None] * torch.conj(torch.fft.rfft(T[k:k+10], n))[:, None], n)[..., :n-L+1].abs() / e * ok; v, i = r.max(-1); V.append(v); I.append(i)
    return torch.cat(V), torch.cat(I)
def unit(T): T = T - T.mean(-1, keepdim=True); return T / T.norm(dim=-1, keepdim=True)
# ---- F: rows are semitones from 100 Hz to 3,200 Hz (61 rows)
SEMI = 100 * 2 ** (np.arange(61) / 12)
def _fb():
    f = np.arange(NF//2 + 1) * R / NF; M = np.zeros((61, len(f)), np.float32)
    for i, c in enumerate(SEMI): w = np.clip(1 - np.abs(12*np.log2(np.maximum(f, 1)/c)), 0, None); M[i] = w / max(w.sum(), 1e-9)
    return torch.tensor(M, device=D)
FB = _fb(); W0 = torch.hann_window(WIN, device=D)
def feat(x):
    """(c, n) at 8 kHz -> (c, 61, frames), 20 a second; dB with a floor 45 under the local peak, less the average of 18 semitones around"""
    x = torch.nn.functional.pad(x, (WIN//2, WIN//2)); fr = x.unfold(-1, WIN, HOP); out = []
    for q in fr.split(4096, 1): out.append(torch.log10((torch.fft.rfft(q * W0, NF).abs()**2 @ FB.T) + 1e-7) * 10)
    S = torch.cat(out, 1).transpose(1, 2)                                              # c, 61, T
    pk = S.amax(1, keepdim=True); pk = torch.nn.functional.max_pool1d(pk, 101, 1, 50); S = torch.maximum(S, pk - 45)
    m = torch.nn.functional.avg_pool1d(S.transpose(1, 2).reshape(-1, 1, 61), 19, 1, 9, count_include_pad=False).reshape(S.shape[0], -1, 61).transpose(1, 2)
    return S - m
SPEEDS = np.arange(-12, 13, .5)                                                        # in semitones; 49 of them
SPEEDS = SPEEDS[SPEEDS <= 12]
def play(x, semis):
    """tape speed: 2**(semis/12) times as fast. numpy in, numpy out; band-limited"""
    from scipy.signal import resample
    n = len(x); m = int(round(n / 2**(semis/12))); return resample(x, m) if m != n else x
def make_templates(S, rate_semis):
    """S (k, n) -> rows (k, 37, L): the 200 to 1,600 Hz rows, moved by round(semis); each row zero-mean, whole thing unit length"""
    x = np.stack([play(s, rate_semis) for s in S]).astype(np.float32); off = int(np.round(rate_semis)); f = feat(torch.tensor(x, device=D))[:, 12+off:49+off]
    f = f[..., 1:-1] if f.shape[-1] > 8 else f; f = f - f.mean(-1, keepdim=True); return f / f.flatten(1).norm(dim=1)[:, None, None], off
def shape_scores(T, off, G, N, tied_only=False):
    """T (k, 37, L), G (c, 61, M) features. For every start row 0..24 -> (25 rows) value (k, c), place in frames"""
    L = T.shape[-1]; M = G.shape[-1]; FT = torch.conj(torch.fft.rfft(T, N)); FG = torch.fft.rfft(G, N)
    c1 = torch.cumsum(torch.nn.functional.pad(G.double(), (1, 0)), -1); c2 = torch.cumsum(torch.nn.functional.pad(G.double()**2, (1, 0)), -1)
    e = (c2[..., L:] - c2[..., :-L]) - (c1[..., L:] - c1[..., :-L])**2 / L; e = torch.cumsum(torch.nn.functional.pad(e, (0, 0, 1, 0)), 1); V = []; I = []; H = []
    A = FT.permute(2, 0, 1)
    for r in range(25):
        q = e[:, r+37] - e[:, r]; ok = q > 37 * L * 1.5**2; q = torch.sqrt(q.clamp(min=1e-6)).float()
        z = torch.bmm(A, FG[:, r:r+37].permute(2, 1, 0)).permute(1, 2, 0); s = torch.fft.irfft(z, N)[..., :M-L+1] / q * ok; v, i = s.max(-1); V.append(v); I.append(i)
    return torch.stack(V), torch.stack(I)
def tied(sem):
    """start rows that count as tied: pitch follows speed, or pitch unchanged, within a semitone"""
    a = int(np.round(sem)) + 12; return sorted({r for r in (a-1, a, a+1, 11, 12, 13) if 0 <= r <= 24})
