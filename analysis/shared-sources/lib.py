"Shared: the set, the controls, the views, laying one picture on another (all on the graphics card)."
import numpy as np, torch, csv, os, math
import torch.nn.functional as Fn
from PIL import Image
H = "analysis/shared-sources/"; dev = "cuda"; torch.set_grad_enabled(False)
VIEW = ["brightness", "red", "green", "blue", "edges"]
TURN = ["as it is", "turned 90", "turned 180", "turned 270", "mirrored", "mirrored, turned 90", "mirrored, turned 180", "mirrored, turned 270"]
def turn(a, u): return torch.rot90(a.flip(-1) if u > 3 else a, u % 4, (-2, -1))
def load():
    "name -> (4 x h x w tensor: colours and mask), video, step"
    Z = np.load(H + "set.npz"); T = {r["name"]: r for r in csv.DictReader(open(H + "set.tsv"), delimiter="\t")}; out = {}
    for k in Z.files:
        a = Z[k].astype(np.float32); m = (a[..., 0] >= 0).astype(np.float32); out[k] = (torch.tensor(np.concatenate([np.where(a < 0, 0, a), m[..., None]], 2)).permute(2, 0, 1), T[k]["video"], tuple(map(int, T[k]["step"].split("x"))))
    return out
def photos(folders):
    names = "astronaut.png brick.png camera.png cell.png chelsea.png coffee.png coins.png grass.png gravel.png hubble_deep_field.jpg ihc.png moon.png retina.jpg rocket.jpg china.jpg flower.jpg".split(); out = {}
    for n in names:
        for d in folders:
            if os.path.exists(d + "/" + n):
                im = Image.open(d + "/" + n).convert("RGB"); f = min(1, 700 / max(im.size)); a = np.asarray(im.resize((round(im.width * f), round(im.height * f)), Image.BOX)).astype(np.float32); out["photo " + n.split(".")[0]] = a; break
    return out
def textures():
    r = np.random.default_rng(11); out = {}; y, x = np.mgrid[:400, :400]
    def noise(p):
        f = np.hypot(np.fft.fftfreq(400)[:, None], np.fft.fftfreq(400)[None]); f[0, 0] = 1; q = np.stack([np.fft.ifft2(np.fft.fft2(r.normal(size=(400, 400))) / f ** p).real for _ in range(3)], 2); q = (q - q.mean((0, 1))) / q.std((0, 1)); return np.clip(128 + 60 * q, 0, 255)
    out["texture clouds"] = noise(1.8); out["texture terrain"] = noise(1.2)
    b = np.repeat(np.cumsum(r.normal(size=(400, 1, 3)), 0), 400, 1); out["texture bands"] = np.clip(128 + 12 * (b - b.mean(0)), 0, 255)
    d = np.zeros((400, 400, 3)); c = noise(1.8)[..., 0]; d[r.random((400, 400)) < np.clip((c - 128) / 200, 0, 1)] = 255; out["texture dots"] = d
    e = np.zeros((400, 400, 3))
    for _ in range(60): i, j, h, w = r.integers(0, 380), r.integers(0, 380), r.integers(5, 120), r.integers(5, 120); e[i:i + h, j:j + w] = r.integers(0, 256, 3)
    out["texture blocks"] = e; s = np.zeros((400, 400, 3))
    for _ in range(40): a, o, q = r.uniform(0, 3.14), r.uniform(-300, 500), r.uniform(1, 5); s[np.abs(np.cos(a) * x + np.sin(a) * y - o) < q] = r.integers(80, 256, 3)
    out["texture lines"] = s; return {k: v.astype(np.float32) for k, v in out.items()}
def wrap(a): a = torch.tensor(np.asarray(a, np.float32)).permute(2, 0, 1); return torch.cat([a, torch.ones_like(a[:1])])
def resize(a, h, w):
    "4 x h x w, colours averaged over the pixels shown"
    q = torch.cat([a[:3] * a[3:], a[3:]])[None]; q = Fn.interpolate(q, (h, w), mode="bilinear", antialias=True, align_corners=False)[0]; m = q[3]; return torch.cat([q[:3] / m.clamp_min(1e-3) * (m > .08), (m > .08).float()[None]])
_g = {}
def blur(a, s):
    k = int(3 * s + .5)
    if s not in _g: x = torch.arange(-k, k + 1, device=dev).float(); g = torch.exp(-x * x / 2 / s / s); _g[s] = g / g.sum()
    g = _g[s]; sh = a.shape; a = a.reshape(-1, 1, *sh[-2:]); a = Fn.conv2d(Fn.conv2d(a, g[None, None, None], padding=(0, k)), g[None, None, :, None], padding=(k, 0)); return a.reshape(sh)
def views(a, broad=6.):
    "five views, broad light off, local contrast evened; mask"
    m = a[3]; c = a[:3]; y = (c * torch.tensor([.299, .587, .114], device=dev)[:, None, None]).sum(0); e = torch.zeros_like(y); mx = m[:, 1:] * m[:, :-1]; my = m[1:] * m[:-1]
    e[:, 1:] += (y[:, 1:] - y[:, :-1]).abs() * mx; e[1:] += (y[1:] - y[:-1]).abs() * my; v = torch.stack([y, c[0], c[1], c[2], e.sqrt()]) * m
    n = blur(m[None], broad).clamp_min(1e-3); v = blur(v, .7) / blur(m[None], .7).clamp_min(1e-2) * m; d = (v - blur(v, broad) / n) * m; sd = (d * d).sum((1, 2), keepdim=True).div(m.sum().clamp_min(1)).sqrt(); loc = (blur(d * d, broad) / n).sqrt(); d = d / (loc + .3 * sd + 1e-3) * m
    n0 = m.sum().clamp_min(1); return (d - d.sum((1, 2), keepdim=True) / n0 * m), m
def work(a, step, side, top):
    "a picture at working size: about side x side pixels of area, longest side at most top, never enlarged"
    h, w = a.shape[1] * step[0], a.shape[2] * step[1]; f = min(1, side / math.sqrt(h * w), top / max(h, w)); return resize(a.to(dev), max(4, round(h * f)), max(4, round(w * f)))
def shuffled(a, seed, n=8):
    "blocks changed over, n x n of them (fewer on thin pictures)"
    ny, nx = max(1, min(n, a.shape[1] // 4)), max(1, min(n, a.shape[2] // 4)); h, w = a.shape[1] // ny, a.shape[2] // nx; p = np.random.default_rng(seed).permutation(ny * nx); b = torch.zeros(4, h * ny, w * nx, device=a.device)
    for i, j in enumerate(p): b[:, i // nx * h:i // nx * h + h, i % nx * w:i % nx * w + w] = a[:, j // nx * h:j // nx * h + h, j % nx * w:j % nx * w + w]
    return b
def windows(a):
    "whole, four corners, middle"
    h, w = a.shape[1:]; p, q = h // 2, w // 2; yield "whole", (0, 0, h, w)
    for n, y, x in (("top left", 0, 0), ("top right", 0, w - q), ("bottom left", h - p, 0), ("bottom right", h - p, w - q), ("middle", (h - p) // 2, (w - q) // 2)): yield n, (y, x, p, q)
