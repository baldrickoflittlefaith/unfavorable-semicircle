"""The second version: the network sees 1.0 s around each place in place of 0.09 s, and meets slowed second sounds in its lessons."""
import numpy as np, torch, torch.nn as nn
import model, plant
from model import *
from plant import *
G = 2                               # one answer inside the network for each 16 samples, doubled at the end to one for each 8
class Net2(nn.Module):
    def __init__(s, c=56, d=(1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1, 4, 16, 64, 256)):
        super().__init__(); s.i = nn.Sequential(nn.Conv1d(3, 40, 17, 4, 8), nn.ReLU(), nn.Conv1d(40, c, 9, 4, 4), nn.ReLU()); s.b = nn.ModuleList(nn.Sequential(nn.Conv1d(c, c, 3, padding=k, dilation=k), nn.GroupNorm(1, c), nn.ReLU(), nn.Dropout(.1), nn.Conv1d(c, c, 1)) for k in d); s.o = nn.Conv1d(c, G, 1)
    def forward(s, x):
        z = torch.stack([x, torch.exp(-(x / .1) ** 2), 4 * torch.diff(x, prepend=x[:, :1])], 1); z = s.i(z)
        for b in s.b: z = z + b(z)
        z = s.o(z); return z.transpose(1, 2).reshape(z.shape[0], -1)
def say2(net, x, L=16 * 27500, pad=16 * 4096):
    o = []; n = len(x) // 16 * 16
    with torch.no_grad():
        for i in range(0, n, L): s = max(0, i - pad); y = net(torch.tensor(x[s:min(n, i + L + pad)][None], dtype=torch.float32))[0].numpy(); o.append(y[(i - s) // Q:(i - s) // Q + min(L, n - i) // Q])
    y = np.concatenate(o); return np.r_[y, np.full(len(x[Q // 2::Q]) - len(y), y[-1])]
def wide2(W, rng, *no):             # as wide(), with the other sounds also slowed up to 16 times, as JALVINSACH's are
    L = library(W, *no); O = [z[:S * 60] for z in L]
    for z in L:
        for v in np.exp(rng.uniform(np.log(1 / 16), np.log(2), 3)): j = rng.integers(max(1, int(len(z) - S * 25 * v - 1))); O.append(np.interp(np.arange(j, min(len(z) - 1, j + S * 25 * v), v), np.arange(len(z)), z).astype("f4"))
    M = [made(rng, S * 30) for _ in range(len(O) // 3)]
    for i, z in enumerate(M):
        if i % 2: v = np.exp(rng.uniform(np.log(1 / 12), 0)); k = np.arange(0, len(z) - 1, v)[:S * 25]; M[i] = np.interp(k, np.arange(len(z)), z).astype("f4")
    return O + M
def solve(W, al, x, L, rng, tag, steps=1400, rounds=0, tell=None):
    net = Net2(); T = tapes(W, al, L, rng, tag, 40, bend=.1); kw = dict(L=65536, n=3); train(net, T, steps, rng, **kw); y = say2(net, x); tell and tell(y)
    for r in range(rounds): A1, B1 = apart(x, y); T = tapes(W, al, L, rng, tag, 10, B1, .7, bend=.1) + tapes(W, A1, L, rng, tag, 10, B1, .7, bend=.1); train(net, T, 300, rng, lr=1e-3, **kw); y = say2(net, x); tell and tell(y)
    return net, y
