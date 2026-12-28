"""Fetch files by git fingerprint from Software Heritage, one at a time. fetch_swh.py LIST.tsv DIR LOG.tsv [MAX]
LIST: git blob, bytes, sha256 (may be empty), name. Checks the fingerprint. Without a login the archive allows 120 requests an hour; stops when it says so."""
import sys, os, time, hashlib, urllib.request, urllib.error
lst, out, log = sys.argv[1:4]; mx = int(sys.argv[4]) if len(sys.argv) > 4 else 118; os.makedirs(out, exist_ok=True); done = {l.split("\t")[0] for l in open(log)} if os.path.exists(log) else set(); k = 0
if not done: open(log, "w").write("git_blob\tbytes\tsha256\tname\n")
for l in open(lst):
    b, s, h, n = l.rstrip("\n").split("\t")
    if b in done: continue
    if k >= mx: break
    k += 1; t = time.time()
    try:
        r = urllib.request.urlopen(urllib.request.Request(f"https://archive.softwareheritage.org/api/1/content/sha1_git:{b}/raw/", headers={"User-Agent": "research-client/1.0"}), timeout=120); d = r.read(); left = int(r.headers.get("X-RateLimit-Remaining") or 99)
    except urllib.error.HTTPError as e:
        print(n, e.code, flush=True)
        if e.code == 429: break
        open(log, "a").write(f"{b}\tHTTP {e.code}\t\t{n}\n"); time.sleep(3); continue
    except Exception as e: print(n, type(e).__name__, flush=True); time.sleep(5); continue
    ok = hashlib.sha1(b"blob %d\0" % len(d) + d).hexdigest() == b; print(n, len(d), "ok" if ok else "WRONG", left, flush=True)
    if ok: open(f"{out}/{b[:12]}_{n}", "wb").write(d); open(log, "a").write(f"{b}\t{len(d)}\t{hashlib.sha256(d).hexdigest()}\t{n}\n")
    if left < 2: break
    time.sleep(max(0, 3 - (time.time() - t)))
