"""Download public files, politely: 3 at a time, each source in its own folder, running total capped.
usage: get.py LIST.tsv OUT_DIR LOG-files.tsv [MAX_FILE_MB] [MAX_TOTAL_MB]    LIST: name<TAB>address.   Skips what is there.
LOG: address, bytes, sha256, local name. Git LFS pointers (real file kept elsewhere) are logged as such and dropped."""
import sys, os, hashlib, urllib.request, urllib.parse, threading, queue, time
lst, out, log = sys.argv[1:4]; mf = float(sys.argv[4] if len(sys.argv) > 4 else 40) * 1e6; mt = float(sys.argv[5] if len(sys.argv) > 5 else 800) * 1e6
os.makedirs(out, exist_ok=True); done = set(l.split("\t")[0] for l in open(log)) if os.path.exists(log) else set(); L = open(log, "a"); q = queue.Queue(); lock = threading.Lock(); tot = [0]; cnt = {}
if not done: L.write("address\tbytes\tsha256\tlocal_name\n")
for l in open(lst):
    n, u = l.rstrip("\n").split("\t")[:2]
    if u not in done: q.put((n, u))
def work():
    while True:
        try: n, u = q.get_nowait()
        except queue.Empty: return
        if tot[0] > mt: return
        s = "ok"; b = b""
        try:
            r = urllib.request.Request(urllib.parse.quote(u, safe=":/?&=%~+,;@!$'()*"), headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(r, timeout=60) as h:
                ln = int(h.headers.get("Content-Length") or 0)
                if ln > mf: s = "too big %d" % ln
                else: b = h.read(int(mf) + 1); s = "too big" if len(b) > mf else "ok"
        except Exception as e: s = "failed " + str(e)[:60]
        if b[:40].startswith(b"version https://git-lfs"): s = "lfs pointer"
        with lock:
            tot[0] += len(b); cnt[s[:11]] = cnt.get(s[:11], 0) + 1
            if s == "ok": open(f"{out}/{n}", "wb").write(b); L.write(f"{u}\t{len(b)}\t{hashlib.sha256(b).hexdigest()}\t{n}\n")
            else: L.write(f"{u}\t{s}\t\t{n}\n")
            L.flush()
T = [threading.Thread(target=work) for _ in range(3)]; [t.start() for t in T]; [t.join() for t in T]; print(cnt, "%.0f MB" % (tot[0]/1e6), q.qsize(), "left")
