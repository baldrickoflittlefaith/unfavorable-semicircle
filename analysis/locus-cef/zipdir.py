"""zipdir.py URL [PATTERN] [OUTFILE [NAME]]: list a remote ZIP's contents by byte ranges; with OUTFILE, take out only the member NAME. Nothing is run. python3 -I -B"""
import sys, io, re, zipfile, urllib.request, shutil
class R(io.RawIOBase):
    def __init__(s, u):
        s.u, s.p, s.got = u, 0, 0; r = s.ask("bytes=0-0"); cr = r.headers.get("Content-Range")
        if not cr: sys.exit("no partial reads: status %s length %s" % (r.status, r.headers.get("Content-Length")))
        s.n = int(cr.split("/")[1]); s.u = r.geturl()
    def ask(s, rng): return urllib.request.urlopen(urllib.request.Request(s.u, headers={"Range": rng, "User-Agent": "curl/8"}), timeout=90)
    def seekable(s): return True
    def readable(s): return True
    def tell(s): return s.p
    def seek(s, o, w=0): s.p = o if w == 0 else s.p+o if w == 1 else s.n+o; return s.p
    def readinto(s, b):
        k = min(len(b), s.n-s.p)
        if k <= 0: return 0
        d = s.ask(f"bytes={s.p}-{s.p+k-1}").read(); b[:len(d)] = d; s.p += len(d); s.got += len(d); return len(d)
r = R(sys.argv[1]); z = zipfile.ZipFile(io.BufferedReader(r, 1 << 20)); pat = sys.argv[2] if len(sys.argv) > 2 else "libcef|cef"
l = z.infolist(); print(r.n, "bytes;", len(l), "members")
for i in l:
    if re.search(pat, i.filename, re.I): print(i.filename, i.file_size, i.compress_size, "crc %08x" % i.CRC, "%d-%02d-%02d" % i.date_time[:3])
if len(sys.argv) > 4:
    with z.open(sys.argv[4]) as f, open(sys.argv[3], "xb") as o: shutil.copyfileobj(f, o, 1 << 22)
print("read", r.got)
