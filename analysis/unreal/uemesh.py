"""Read the source mesh (points and triangles) out of an Unreal 4 static-mesh .uasset. Data only; nothing in the file is run.
FRawMesh = version, licensee version, material list, smoothing list, points (3 floats each), triangle corners; stored plain or in zlib blocks.
If there is none (skeletal or cooked meshes), take any plain list of points: 12, count, 12, count, floats (position vertex buffer), or a long run of sane floats."""
import struct, zlib, numpy as np
TAG = b"\xc1\x83\x2a\x9e\0\0\0\0"


def blobs(b):
    """Every zlib-compressed bulk block, unpacked."""
    i = b.find(TAG, 32)
    while i >= 0:
        try:
            bs, cs, us = struct.unpack_from("<3q", b, i + 8)
            if 0 < us < 1 << 29 and 0 < bs <= 1 << 22:
                n = -(-us // bs); t = struct.unpack_from("<%dq" % (2 * n), b, i + 32); p = i + 32 + 16 * n; o = []
                for k in range(n): o.append(zlib.decompress(b[p:p + t[2 * k]])); p += t[2 * k]
                yield b"".join(o)
        except Exception: pass
        i = b.find(TAG, i + 4)


def raw(b):
    """All FRawMesh structures in a byte string, largest first."""
    out = []; a = np.frombuffer(b[:len(b) // 1], np.uint8)
    for ver in (1, 0):
        pat = struct.pack("<2i", ver, 0); i = b.find(pat)
        while i >= 0:
            try:
                p = i + 8; n = struct.unpack_from("<i", b, p)[0]
                if 0 < n < 3000000 and p + 8 + 8 * n < len(b) and struct.unpack_from("<i", b, p + 4 + 4 * n)[0] == n:
                    p += 8 + 8 * n; v = struct.unpack_from("<i", b, p)[0]; q = p + 4 + 12 * v
                    if 2 < v < 3000000 and q + 4 < len(b) and struct.unpack_from("<i", b, q)[0] == 3 * n:
                        V = np.frombuffer(b, "<f4", 3 * v, p + 4).reshape(-1, 3); F = np.frombuffer(b, "<i4", 3 * n, q + 4).reshape(-1, 3)
                        if np.isfinite(V).all() and F.min() >= 0 and F.max() < v: out.append((V.astype(float), F)); i = q + 12 * n
            except struct.error: pass
            i = b.find(pat, i + 1)
    return sorted(out, key=lambda m: -len(m[1]))


def positions(b):
    """Position vertex buffers: stride 12, count, element size 12, count, floats. No triangles."""
    out = []; i = b.find(b"\x0c\0\0\0")
    while i >= 0:
        if i + 16 < len(b):
            n, s, m = struct.unpack_from("<3i", b, i + 4)
            if s == 12 and n == m and 20 < n < 3000000 and i + 16 + 12 * n <= len(b):
                V = np.frombuffer(b, "<f4", 3 * n, i + 16).reshape(-1, 3)
                if np.isfinite(V).all() and abs(V).max() < 1e6 and np.ptp(V, 0).min() >= 0: out.append((V.astype(float), None))
        i = b.find(b"\x0c\0\0\0", i + 1)
    return sorted(out, key=lambda m: -len(m[0]))


def read(path):
    b = open(path, "rb").read(); parts = [b] + list(blobs(b))
    r = [m for p in parts for m in raw(p)]
    if r: return "source mesh", max(r, key=lambda m: len(m[1]))
    r = [m for p in parts for m in positions(p)]
    if r: return "points only", max(r, key=lambda m: len(m[0]))
    return "none", None


if __name__ == "__main__":
    import sys, glob, collections
    C = collections.Counter()
    for f in sorted(x for d in sys.argv[1:] for x in glob.glob(d + "/*.uasset")):
        k, m = read(f); C[k] += 1
        if "-v" not in sys.argv: print(k, f.split("/")[-1], *(() if m is None else (len(m[0]), 0 if m[1] is None else len(m[1]), np.ptp(m[0], 0).round())))
    print(C)
