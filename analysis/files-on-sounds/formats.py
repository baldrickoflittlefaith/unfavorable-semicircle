"""formats.py : bytes -> heights (about -128 to 128) by format. s16a / s16b: two-byte numbers that begin at an even / odd byte; vox: two heights a byte, high half first (vox.so, made from analysis/program-files/vox.c)."""
import ctypes, os, numpy as np
i = np.arange(256) ^ 0x55; m = (i & 15) << 4; e = (i & 0x70) >> 4; al = np.where(e == 0, m+8, (m+0x108) << np.maximum(e-1, 0)); al = np.where(i & 128, al, -al)/256.
u = ~np.arange(256) & 255; um = (((u & 15) << 3)+0x84 << ((u & 0x70) >> 4))-0x84; ul = np.where(u & 128, -um, um)/256.; b = np.arange(256)
TAB = {"u8": b-128., "s8": (b+128) % 256-128., "alaw": al, "ulaw": ul, "alawtop": al[b ^ 128]}; TAB = {k: v.astype("f4") for k, v in TAB.items()}
def heights(q, f):
    q = np.ascontiguousarray(q)
    if f in TAB: return TAB[f][q]
    if f[:3] == "s16": q = q[(f[3] == "b"):]; return np.frombuffer(q[:len(q)//2*2].tobytes(), "<i2").astype("f4")/256
    v = ctypes.CDLL(os.environ["VOX_SO"]).vox; v.argtypes = [ctypes.c_void_p, ctypes.c_long, ctypes.c_void_p]; o = np.empty(2*len(q), "f4"); v(q.ctypes.data, len(q), o.ctypes.data); return o
def to_byte(k, f): return k//2 if f == "vox" else 2*k+(f[3] == "b") if f[:3] == "s16" else k
def per_byte(f): return 2. if f == "vox" else .5 if f[:3] == "s16" else 1.
