"""Asks public files for their first 1,024 bytes and reads the numbers of names, exports and imports from them. One request at a time, with a pause; nothing is stored but the numbers.
usage: python3 -I counts.py LIST.tsv OUT.tsv SECONDS     LIST: sort key, git blob, bytes, address"""
import sys, re, struct, time, http.client, urllib.parse, os
lst, out, lim = sys.argv[1], sys.argv[2], float(sys.argv[3])
def head(b):
    p = [0]; i = lambda: (p.__setitem__(0, p[0] + 4), struct.unpack_from("<i", b, p[0] - 4)[0])[1]
    if i() & 0xffffffff != 0x9E2A83C1: return None
    leg = i(); i() if leg != -4 else 0; v = i(); i()
    if leg <= -2:
        for _ in range(i()):
            p[0] += 8 if leg == -2 else 20
            if -5 <= leg < -2: n = i(); p[0] += n if n > 0 else -2 * n
    h = i(); n = i(); p[0] += n if n > 0 else -2 * n; i(); nc, no = i(), i()
    if v >= 459: i(); i()
    ec, eo, ic, io, dep = i(), i(), i(), i(), i(); return v, h, nc, no, ec, eo, ic, io, dep
done = set(l.split("\t")[0] for l in open(out)) if os.path.exists(out) else set(); O = open(out, "a"); t0 = time.time(); c = None; k = 0
for l in open(lst):
    key, blob, size, url = l.rstrip("\n").split("\t"); low = url.lower()
    if blob in done or re.search(r"texture|/t_|_d\.uasset|_n\.uasset|_m\.uasset|audio|sound|mesh|/sm_|/s_|anim|/materials?/|music|wave|shape_|particle|/sk_", low.split("/head/")[1]) and not low.endswith(".umap"): continue
    if time.time() - t0 > lim: break
    u = urllib.parse.urlsplit(url); r = "?"
    for turn in (0, 1):
        try:
            c = c or http.client.HTTPSConnection(u.netloc, timeout=30); c.request("GET", urllib.parse.quote(urllib.parse.unquote(u.path)), headers={"Range": "bytes=0-1023", "User-Agent": "file-size-check"}); a = c.getresponse(); b = a.read(1100)
            if a.status not in (200, 206): r = "status %d" % a.status; c.close(); c = None; break
            if a.status == 200: c.close(); c = None
            h = head(b); r = "no package" if h is None else "\t".join(map(str, h)); break
        except Exception as e: r = "failed " + type(e).__name__; c = None
    if r == "status 429": print("asked to stop"); break
    O.write(f"{blob}\t{size}\t{url}\t{r}\n"); O.flush(); k += 1; time.sleep(.25)
print(k, "asked in %.0f s" % (time.time() - t0))
