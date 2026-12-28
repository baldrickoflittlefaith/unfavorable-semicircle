"""Reads one member of a remote Blizzard archive (MPQ) by byte ranges, without fetching the rest and without running anything.
  python3 -I -B mpq_member.py ADDRESS                    lists the names it holds
  python3 -I -B mpq_member.py ADDRESS NAME OUTFILE       writes one member as stored (a patch stays a patch: it begins with PTCH)"""
import sys, subprocess, struct, zlib, bz2, lzma, time
T = [0] * 0x500; s = 0x100001
for i in range(256):
    for k in range(5): s = (s * 125 + 3) % 0x2AAAAB; a = (s & 0xffff) << 16; s = (s * 125 + 3) % 0x2AAAAB; T[i + k * 256] = a | (s & 0xffff)
def H(n, t):
    a, b = 0x7FED7FED, 0xEEEEEEEE
    for c in n.upper().replace("/", "\\").encode(): a = T[t * 256 + c] ^ (a + b) & 0xffffffff; b = (c + a + b + (b << 5) + 3) & 0xffffffff
    return a
def dec(d, k):
    b = 0xEEEEEEEE; out = []; n = len(d) // 4
    for v in struct.unpack(f"<{n}I", d[:n * 4]): b = (b + T[0x400 + (k & 255)]) & 0xffffffff; v ^= (k + b) & 0xffffffff; out.append(v); k = ((~k << 21) + 0x11111111 | k >> 11) & 0xffffffff; b = (v + b + (b << 5) + 3) & 0xffffffff
    return struct.pack(f"<{n}I", *out) + d[n * 4:]
def rng(u, a, n):
    time.sleep(1.1); r = subprocess.run(["curl", "-sSfL", "-m", "110", "-A", "Mozilla/5.0 (compatible; plain-fetch)", "-r", f"{a}-{a+n-1}", u], capture_output=True); assert not r.returncode, r.stderr.decode(); return r.stdout
def unpack(q, want):
    if len(q) >= want: return q
    m, q = q[0], q[1:]
    if m == 2: return zlib.decompress(q)
    if m == 16: return bz2.decompress(q)
    if m == 18: return lzma.LZMADecompressor(lzma.FORMAT_ALONE).decompress(q[1:], want)
    raise ValueError(f"method {m}")
class MPQ:
    def __init__(s, u):
        s.u = u; h = rng(u, 0, 208); assert h[:4] == b"MPQ\x1a", h[:8]; hs, asz, v, sh, hp, bp, hn, bn = struct.unpack_from("<IIHHIIII", h, 4); s.sec = 512 << sh; hc, bc = hn * 16, bn * 16
        if v >= 3: hc, bc = struct.unpack_from("<QQ", h, 0x44)
        def tab(p, c, n, key): d = dec(rng(u, p, c), H(key, 3)); return d if c == n * 16 else unpack(d, n * 16)
        s.hash = list(struct.iter_unpack("<IIHHI", tab(hp, hc, hn, "(hash table)"))); s.block = list(struct.iter_unpack("<IIII", tab(bp, bc, bn, "(block table)")))
    def find(s, n):
        a, b = H(n, 1), H(n, 2); return next((s.block[r[4]] for r in s.hash if r[0] == a and r[1] == b and r[4] < len(s.block)), None)
    def read(s, n):
        p, c, z, fl = s.find(n); d = rng(s.u, p, c); pre = 0; hd = b""; 
        if fl & 0x100000: pre, = struct.unpack_from("<I", d); hd = d[:pre]; z = struct.unpack_from("<I", d, 8)[0] if fl & 0x100000 else z
        d = d[pre:]; k = None
        if fl & 0x10000: k = H(n.split("\\")[-1].split("/")[-1], 3); k = (k + p ^ z) & 0xffffffff if fl & 0x20000 else k
        if fl & 0x1000000: return n, fl, hd, unpack(dec(d, k) if k else d, z)
        if not fl & 0x200: return n, fl, hd, d
        m = -(-z // s.sec) + 1 + (1 if fl & 0x4000000 else 0); o = d[:4 * m]; o = dec(o, k - 1 & 0xffffffff) if k else o; o = struct.unpack(f"<{m}I", o); out = []
        for i in range(-(-z // s.sec)): q = d[o[i]:o[i + 1]]; q = dec(q, k + i & 0xffffffff) if k else q; out.append(unpack(q, min(s.sec, z - i * s.sec)))
        return n, fl, hd, b"".join(out)
if __name__ == "__main__":
    M = MPQ(sys.argv[1])
    if len(sys.argv) == 2:
        for l in M.read("(listfile)")[3].decode("utf8", "replace").split(): b = M.find(l); print(l, *(b[1:3] if b else ("-", "-")), hex(b[3]) if b else "")
    else: n, fl, hd, d = M.read(sys.argv[2]); open(sys.argv[3], "wb").write(d); print(n, hex(fl), "header", hd[:40].hex(), len(d), d[:4])
