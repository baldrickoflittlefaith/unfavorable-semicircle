"""decode.py: bytes from the values. y(t) = (-1)^t x(t) = law(byte) + slow drift; drift = pitches under `cut` of the clock, which the sound lacks. law: alaw, ulaw, s8."""
import numpy as np, scipy.fft as sf
def law(kind):
    b = np.arange(256)
    if kind == "s8": return ((b+128) % 256-128).astype(float)
    if kind == "u8": return b-128.
    if kind == "alaw":
        a = b ^ 0x55; s = (a & 0x70) >> 4; m = (a & 15) << 4; v = np.where(s == 0, m+8, (m+0x108) << np.maximum(s-1, 0)); return np.where(a & 128, v, -v)/256
    a = ~b & 255; s = (a & 0x70) >> 4; m = (((a & 15) << 3)+0x84 << s)-0x84; return np.where(a & 128, -m, m)/256
def decode(y, kind="alaw", it=50, cut=.032, s0=8., s1=.6, g=4, prior=None, c=0.):
    """returns bytes, the wave with its drift put back, scatter left (units of 1/128), byte frequencies, mean log likelihood. c: first guess of the drift"""
    L = law(kind); n = len(y); F = sf.rfft(y); q = np.arange(len(F))/n; free = q < cut; x = y+c; par = np.arange(n) % g; G = np.arange(-170, 170.01, .25)
    P = np.full((g, 256), 1/256) if prior is None else prior.copy(); D = -.5*(G[:, None]-L[None])**2
    for i in range(it):
        s = s0*(s1/s0)**(i/(it-1)); K = np.exp(D/s/s); e = np.empty(n)
        for k in range(g):
            W = K*P[k]+1e-300; z = W.sum(1); j = np.clip(np.round((x[par == k]+170)*4).astype(int), 0, len(G)-1); e[par == k] = (W@L/z)[j]; h = np.bincount(j, minlength=len(G)); P[k] = (W/z[:, None]*h[:, None]).sum(0)+.3; P[k] /= P[k].sum()
        Y = sf.rfft(e); Y[~free] = F[~free]; x = sf.irfft(Y, n)
    b = np.empty(n, int)
    for k in range(g): b[par == k] = (np.log(P[k])[None]-.5*((x[par == k][:, None]-L[None])/s1)**2).argmax(1)
    like = float(np.mean([np.log((np.exp(-.5*((x[par == k][:, None]-L[None])/s1)**2)*P[k]).sum(1)+1e-12).mean() for k in range(g)])); return b, x, float((x-L[b]).std()), P, like
def load(V, name, low=1, a=0, b=None):
    """mean of the two YouTube copies, in units of 1/128, every second value turned over; low = parity of the places of the low bytes; a, b = the stretch, read from memory-mapped files"""
    x = np.load(f"{V}/{name}.npy", mmap_mode="r")[a:b].astype("f8"); x += np.load(f"{V}/{name}.aac.npy", mmap_mode="r")[a:b]; x *= 64; x[(a+low+1) % 2::2] *= -1; return x
def parity(V, name):
    """the low bytes take few heights and never lie far out: the parity with the smaller spread"""
    a = np.load(f"{V}/{name}.npy", mmap_mode="r")[100000:300000]; return int(a[1::2].std() < a[::2].std())
