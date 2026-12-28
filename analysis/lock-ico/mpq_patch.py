"""Applies Blizzard's own patch members (PTCH) to a program held as data. Checks the two MD5 sums that each patch carries.
  python3 -I -B mpq_patch.py OLD PATCH NEW"""
import sys, struct, hashlib
def rle(d):
    n, = struct.unpack_from("<I", d); o = bytearray(n); i, p = 4, 0
    while i < len(d) and p < n:
        c = d[i]; i += 1
        if c & 128: k = (c & 127) + 1; o[p:p + k] = d[i:i + k]; i += k; p += k
        else: p += c + 1
    return bytes(o[:n])
def apply(old, d):
    assert d[:4] == b"PTCH", d[:16]; size, before, after = struct.unpack_from("<III", d, 4); assert d[16:20] == b"MD5_"; a, b = d[24:40], d[40:56]; assert d[56:60] == b"XFRM"; xs, = struct.unpack_from("<I", d, 60); kind = d[64:68]; q = d[68:]
    print("  patch", kind, before, "->", after, "| md5 before", a.hex(), "after", b.hex())
    if hashlib.md5(old).digest() == b: print("  already at that version"); return old
    assert kind == b"COPY" or hashlib.md5(old).digest() == a, "wrong starting version"
    if kind == b"COPY": new = q[:after]
    else:
        if q[:8] != b"BSDIFF40": q = rle(q)
        assert q[:8] == b"BSDIFF40"; c, e, n = struct.unpack_from("<QQQ", q, 8); C = q[32:32 + c]; D = q[32 + c:32 + c + e]; X = q[32 + c + e:]; o = bytearray(); i = j = p = 0
        for add, mov, seek in struct.iter_unpack("<III", C):
            z = old[p:p + add].ljust(add, b"\0"); o += bytes((x + y) & 255 for x, y in zip(D[i:i + add], z)); i += add; p += add; o += X[j:j + mov]; j += mov; p += -(seek & 0x7fffffff) if seek >> 31 else seek
        new = bytes(o[:n])
    assert hashlib.md5(new).digest() == b, "result does not match its checksum"; return new
if __name__ == "__main__": open(sys.argv[3], "wb").write(apply(open(sys.argv[1], "rb").read(), open(sys.argv[2], "rb").read()))
