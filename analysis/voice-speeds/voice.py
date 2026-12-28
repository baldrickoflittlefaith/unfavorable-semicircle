"""The 36 characters of the usual voice, looked for in a sound at any speed from 1/4 to 2. Used by the other programs here.

A window holds the same length of VOICE time at every speed (131,072 values at 3,600 a second, 36.4 s), so the characters need one spectrum each.
Speed v: the voice was played v times as fast. Both are evened by the spectrum of the sound in the window."""
import json, math, subprocess, sys
from pathlib import Path
import numpy as np, torch

ROOT = Path(__file__).resolve().parents[2]
RATE, N, REAL = 3600, 1 << 17, 8000          # values a second of voice time, values in a window, values a second of the decoded sound
HOP = N - 4 * RATE                           # windows overlap by 4 s of voice time
SPEEDS = [.25 * math.exp(.002 * i) for i in range(1040)]
TURNED, OFF = .9, .85                        # a character must keep less than this share of its score when turned round, and when the speed is 2% off
PRIMES = [p for p in range(2, 128) if all(p % q for q in range(2, p))]
PARTS = 8                                    # the best place of each character is kept in each eighth of a window


def decode(path, rate, channels=1, start=None, length=None):
    c = ["ffmpeg", "-nostdin", "-v", "error"] + (["-ss", str(start)] if start is not None else []) + (["-t", str(length)] if length else [])
    c += ["-i", str(path), "-map", "0:a:0", "-ac", str(channels), "-ar", str(rate), "-f", "f32le", "-"]
    raw = subprocess.run(c, stdin=subprocess.DEVNULL, capture_output=True).stdout
    return np.frombuffer(raw[:len(raw) // 4 * 4], np.float32)


def reading(rate):
    """The 36 characters as cut from the one recording."""
    x = decode(next((ROOT / "viewer/review/source").glob("♐100453-*")), rate, 1, 0, 120)
    cut = json.loads((ROOT / "viewer/review/segments.json").read_text())
    return {s["letter"]: x[int((s["start"] - .03) * rate):int((s["start"] + max(s["length"], .3) + .05) * rate)] for s in cut}


def smooth(n):
    """The next even length up whose factors are all below 128: fast to transform, and never more than about 0.01% away."""
    n += n % 2
    while True:
        k = n
        for p in PRIMES:
            while k % p == 0: k //= p
        if k == 1: return n
        n += 2


class Matcher:
    def __init__(self, device="cpu"):
        self.d = device; r = reading(RATE); self.names = list(r)
        t = torch.zeros(len(r), N, device=device)
        for i, x in enumerate(r.values()): t[i, :len(x)] = torch.tensor(x.copy(), device=device)
        self.len = [len(x) for x in r.values()]
        self.T = torch.fft.rfft(t); self.P = self.T.abs() ** 2
        self.blocks = sorted({-(-n // 360) * 360 for n in self.len}); self.of = torch.tensor([self.blocks.index(-(-n // 360) * 360) for n in self.len], device=device)
        k = torch.arange(N // 2 + 1, device=device) * RATE / N; self.band = ((k > 90) & (k < 1700)).float()
        shift = torch.tensor([n - 1 for n in self.len], device=device)[:, None] * torch.arange(N // 2 + 1, device=device)[None]
        a = -2 * math.pi * (shift % N).double() / N
        self.R = torch.conj(self.T) * torch.polar(torch.ones_like(a), a).to(torch.complex64)      # the same characters played backward

    def windows(self, x, starts, speed):
        """Sound pieces beginning at the given values of x, as one batch; the true speed after rounding."""
        m = smooth(round(REAL * N / (RATE * speed))); out = torch.zeros(len(starts), m, device=self.d)
        for i, s in enumerate(starts):
            y = x[s:s + m]; out[i, :len(y)] = y
        return out, REAL * N / (RATE * m)

    def even(self, w):
        """Evened spectrum times its own weight, the weight, and the running loudness for each length of character."""
        X = torch.fft.rfft(w)[:, :N // 2 + 1]; p = X.abs().double() ** 2; h = 728
        c = torch.nn.functional.pad(p.cumsum(1), (1, 0)); i = torch.arange(N // 2 + 1, device=self.d)
        p = (c[:, (i + h).clamp(max=N // 2 + 1)] - c[:, (i - h).clamp(min=0)]) / (2 * h); top = p.max(1, keepdim=True).values
        g = self.band * (1 / (p + top * 1e-6 + 1e-20)).float()             # the square of the weight
        z = torch.fft.irfft(X * g.sqrt(), N).double() ** 2; c = torch.nn.functional.pad(z.cumsum(1), (1, 0)); mean = c[:, -1:] / N
        e = [torch.maximum((torch.cat([c[:, b:], c[:, -1:].expand(-1, b)], 1) - c)[:, :N], .2 * b * mean) for b in self.blocks]
        return X * g, g, torch.stack([(1 / (q + 1e-20)).sqrt().float() for q in e], 1), (top[:, 0] > 1e-9)

    def curves(self, ev, backward, chars=None):
        """Likeness of each character at each place: batch x characters x values."""
        Y, g, inv, _ = ev; ch = torch.arange(len(self.names), device=self.d) if chars is None else chars
        T = (self.R if backward else self.T)[ch]; e = (torch.einsum("cf,bf->bc", self.P[ch], g) * 2 / N).clamp(min=1e-20).sqrt()
        q = torch.fft.irfft(Y[:, None] * torch.conj(T)[None], N).abs_(); q *= inv[:, self.of[ch]]; q /= e[:, :, None]
        q[:, :, N - 2880:] = 0; return q                                   # no place whose character would run past the end

    def peaks(self, ev, backward, step=12):
        """Best likeness and its place for each character in each eighth of the window."""
        v, t = [], []
        for i in range(0, len(self.names), step):
            q = self.curves(ev, backward, torch.arange(i, min(i + step, len(self.names)), device=self.d)); q = q.view(*q.shape[:2], PARTS, -1)
            m = q.max(3); v.append(m.values); t.append(m.indices + torch.arange(PARTS, device=self.d) * (N // PARTS))
        return torch.cat(v, 1), torch.cat(t, 1)

    def judge(self, x, start, speed, backward, low, own=None, raw=False):
        """All characters of one window that reach `low`, are sharp in speed, and fit better in their own direction. [(score, second, character, share
        left when turned round, share left 2% off)], best first; `raw` keeps those that fail the two rules."""
        w, v = self.windows(x, [start], speed); ev = self.even(w); s, t = own if own is not None else [a[0] for a in self.peaks(ev, backward)]
        c = [(float(s[i, j]), int(t[i, j]), i) for i, j in (s >= low).nonzero().tolist()]
        if not c: return []
        ch = sorted({i for *_, i in c}); at = {i: k for k, i in enumerate(ch)}; idx = torch.tensor(ch, device=self.d)
        other = self.curves(ev, not backward, idx)[0]; side = []
        for f in (1.02, 1 / 1.02):
            w2, v2 = self.windows(x, [start], speed * f); side.append((self.curves(self.even(w2), backward, idx)[0], v2 / v))
        out = []
        for a, p, i in sorted(c, reverse=True):
            cut = lambda q, m, r: float(q[max(0, m - r):m + r].max()) if m - r < N else 0.
            b, d = cut(other[at[i]], p, 720) / a, max(cut(q[at[i]], round(p * f), 360) for q, f in side) / a
            if raw: out.append((a, p, i, b, d)); continue
            if b < TURNED and d < OFF and all(abs(p - o[1]) > .25 * RATE for o in out): out.append((a, p, i, b, d))
        return [(a, p / RATE, self.names[i], b, d) for a, p, i, b, d in out]


def word(found, k=2):
    """The k-th best character: a window scores what k characters reach."""
    return found[k - 1][0] if len(found) >= k else 0.
