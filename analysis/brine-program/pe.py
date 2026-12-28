"""pe.py FILE_OR_URL ...: sections of a 64-bit Windows program and size of its function table. URLs are read by ranges, first 4 KB only."""
import sys, struct, urllib.request, os
def head(u, a=0, n=4096):
    if u.startswith("http"): return urllib.request.urlopen(urllib.request.Request(u, headers={"Range": f"bytes={a}-{a+n-1}", "User-Agent": "Mozilla/5.0"}), timeout=60).read(n)
    f = open(u, "rb"); f.seek(a); return f.read(n)
def secs(b):
    p = struct.unpack_from("<I", b, 60)[0]; m, n = struct.unpack_from("<HH", b, p+4); t = struct.unpack_from("<I", b, p+8)[0]; o = struct.unpack_from("<H", b, p+20)[0]; s = []
    for i in range(n): q = p+24+o+40*i; s.append((b[q:q+8].rstrip(b"\0").decode("latin1"),)+struct.unpack_from("<IIII", b, q+8))
    return m, t, s                                              # name, virtual size, address, raw size, raw place
if __name__ == "__main__":
    for u in sys.argv[1:]:
        try: m, t, s = secs(head(u))
        except Exception as e: print(u, "ERR", e); continue
        pd = [x for x in s if x[0] == ".pdata"]; print(u.split("/dist/")[-1][-60:], hex(m), "size", max(x[3]+x[4] for x in s), "rows", pd[0][1]/12 if pd else None, " ".join(f"{x[0]}@{x[2]:x}+{x[1]:x}/file{x[4]:x}" for x in s), flush=True)
