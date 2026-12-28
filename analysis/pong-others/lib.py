"""lib.py : shared by the tests of CHECKS.txt. Run from the project folder. Files are only read as bytes."""
import sys, os, re, struct, pickle, bisect, numpy as np
R = os.environ.get("ROOT", os.getcwd()); S15 = R + "/analysis/season15/"
CL = {"809259": ("8f9439bb", "u8", 2, "ue4/names_8f9439bb.txt"), "150399": ("fa8ce465", "alaw", 1, "files/names_fa8ce465.txt"), "176309": ("d66ea459", "s8", 1, "ue4/names_d66ea459.txt"), "990284": ("d23dbbbe", "s16", 1, "ue4/names_d23dbbbe.txt"), "719594": ("ff765913", "s16", 1, "ue4/names_ff765913.txt")}
B = np.arange(256)
def alaw():
    t = []
    for b in range(256):
        i = b ^ 0x55; m = (i & 15) << 4; e = (i & 0x70) >> 4; v = m+8 if e == 0 else (m+0x108) << (e-1); t.append(v if i & 0x80 else -v)
    return np.array(t)/32768
TAB = {"u8": (B-128)/128, "s8": ((B+128) % 256-128)/128, "alaw": alaw()}
def noise(c):
    k, e, ch, _ = CL[c]; d = pickle.load(open(S15+"inputs/noise.pkl", "rb")); a = [v for m, v in d.items() if m.startswith(k)][0]["a"].astype(float)
    return (a[1600:].reshape(-1) if ch == 2 else a[1600:, 0])*128
def fir(c): return np.load(S15+"files/fir/fir_%s.npy" % CL[c][0])
def wave(b, c, ph=0):
    """the sound that these bytes give in the format of noise c, with its blur, x 128; ph = half of a 16-bit value"""
    _, e, ch, _ = CL[c]; b = np.asarray(b, "u1")[ph:]; H = fir(c)
    if e == "s16": b = b[:len(b)//2*2]; x = (b[0::2].astype(int)+256*b[1::2].astype(int)); x = ((x+32768) % 65536-32768)/32768.
    else: x = TAB[e][b]
    x = x*128
    if ch == 1: return np.convolve(x, H, "same")
    n = len(x)//2*2; y = np.zeros(n)
    for q in (0, 1): y[q::2] = np.convolve(x[:n][q::2], H, "same")
    return y
def slots(c):
    o = []
    for l in open(S15+CL[c][3]):
        m = re.match(r"\s*(\d+)\s+(\d+) (.*)", l)
        if m and "LLR" not in l: t = m[3]; o.append((int(m[1]), int(m[2]), None if t.startswith("?") else t.split()[0]))
    return o
def names(b):
    """name table of a package: (version, names, complete?)"""
    try:
        if b[:4] != b"\xc1\x83\x2a\x9e": return None
        u = lambda p: struct.unpack_from("<i", b, p)[0]; leg = u(4); p = 8+(4 if leg != -4 else 0); v = u(p); p += 8
        if leg <= -2:
            n = u(p); p += 4
            for _ in range(n):
                if leg == -2: p += 8
                elif leg >= -5: p += 20; p += 4+u(p)
                else: p += 20
        p += 4; n = u(p); p += 4+(n if n >= 0 else -2*n); p += 4; nc, no = u(p), u(p+4); p = no; o = []
        for _ in range(nc):
            n = u(p); p += 4
            if n < 0: o.append("\1"*(-n-1)); p += -2*n
            else: o.append(b[p:p+n-1].decode("latin1")); p += n
            if n == 0 or abs(n) > 1100 or p > len(b): return v, o, False
            if v >= 504: p += 4
        return v, o, True
    except (struct.error, IndexError): return None
def misfits(c, S, p, L, ws):
    """rms misfit of words ws (all of length L) at the place p of the length field"""
    _, e, ch, _ = CL[c]; lead = 25*ch*2; lead += (lead-p) % 2; A = np.zeros((len(ws), lead+4+L+lead), "u1"); A[:, :lead] = 0
    A[:, lead-6*1:lead-1] = 101; A[:, lead] = L+1; A[:, lead+4:lead+4+L] = np.array([list(w.encode("latin1")) for w in ws], "u1"); A[:, lead+4+L+1] = 15; A[:, lead+4+L+5:lead+4+L+11] = 101
    H = fir(c); J = (len(H)-1)//2
    if e == "s16": X = A[:, :A.shape[1]//2*2]; X = X[:, 0::2].astype(int)+256*X[:, 1::2].astype(int); X = ((X+32768) % 65536-32768)/256.; i0 = (lead+4+1)//2; i1 = (lead+4+L)//2; s0 = (p+4+1)//2; st = 1
    else: X = TAB[e][A]*128; i0 = lead+4; i1 = i0+L; s0 = p+4; st = ch
    if i1 <= i0 or s0+i1-i0 > len(S): return np.full(len(ws), 99.)
    Y = np.zeros((len(ws), i1-i0))
    for j in range(-J, J+1): Y += H[j+J]*X[:, i0-j*st:i1-j*st]
    return np.sqrt(((Y-S[s0:s0+i1-i0])**2).mean(1))
