#!/usr/bin/env python3
"""Pictures of wiki pages as they are in wiki/pages now, without a build: python3 tools/preview.py OUTDIR PAGE [PAGE ...] [--full] [--do='JAVASCRIPT']

Draws only the named pages (their file names, such as lock), with the project's own wiki/build.py, into a temporary folder,
and photographs them with tools/look.mjs. Everything else comes from the site on port 8793, which is not changed.
Not seen here: other pages' changes (menus and links are drawn new only on the named pages), new code pages, the search,
and links to headings that are missing. A page still needs a build before it is on the site.
"""
import http.server, os, re, shutil, subprocess, sys, tempfile, threading, urllib.error, urllib.request
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
LIVE = "http://127.0.0.1:8793"
flags = [a for a in sys.argv[1:] if a.startswith("--")]
out, *names = [a for a in sys.argv[1:] if not a.startswith("--")] or [""]
names = [n.removeprefix("/wiki/").strip("/") for n in names]
if not names or "--all" in flags or "files" in names:   # the list of files names every code page, which are not made here
    sys.exit(__doc__)
out = os.path.abspath(out)
os.nice(5)
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "wiki")); sys.argv = ["build.py", "--check"]
import build as b


class Done(Exception):
    pass


class All:   # every code page counts as made already: the site has them
    def __contains__(self, x): return True
    def __iter__(self): return iter(())
    def add(self, x): pass


def stop(*_):
    raise Done


def search_files():   # the pages name these three files with their fingerprints
    for n in ("search", "search-text", "search-numbers"):
        shutil.copy(b.LIVE_SITE / f"{n}.json", b.SITE)


def draw(p, whole=b.render):
    if not seen:
        if unknown := [n for n in names if n not in b.pages]:
            sys.exit(f"no page of this name in wiki/pages: {', '.join(unknown)}. (Home and the lists need a build.)")
    seen.append(p["slug"])
    if p["slug"] in names:
        whole(p)


class Answer(http.server.BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.0"
    def log_message(self, *a): pass
    def do_GET(self):
        try:
            self.answer()
        except (BrokenPipeError, ConnectionResetError):
            pass
    def answer(self):
        r = b.routes.get(unquote(self.path.partition("?")[0])); part = self.headers.get("Range")
        if r:
            p = b.SITE / r["path"].removeprefix("wiki/_site/") if r["path"].startswith("wiki/_site/") else ROOT / r["path"]
            data = p.read_bytes(); n = len(data); m = re.fullmatch(r"bytes=(\d+)-(\d*)", part or "")
            first, last = (int(m[1]), min(n - 1, int(m[2] or n))) if m else (0, n - 1)
            self.send_response(206 if m else 200)
            for k, v in (("Content-Type", r["mime"]), ("Content-Length", last - first + 1), ("Accept-Ranges", "bytes"), *([("Content-Range", f"bytes {first}-{last}/{n}")] if m else [])):
                self.send_header(k, str(v))
            self.end_headers(); self.wfile.write(data[first:last + 1])
            return
        try:
            a = urllib.request.urlopen(urllib.request.Request(LIVE + self.path, headers={"Range": part} if part else {}), timeout=60)
        except urllib.error.HTTPError as e:
            a = e
        self.send_response(a.status)
        for k in ("Content-Type", "Content-Length", "Content-Range", "Accept-Ranges", "Location", "Content-Encoding"):
            if v := a.headers.get(k): self.send_header(k, v)
        self.end_headers(); shutil.copyfileobj(a, self.wfile)


seen, folder = [], tempfile.mkdtemp(prefix="wiki-look-")
try:
    b.SITE = Path(folder) / "site"
    b.done, b.search_files, b.render, b.forward, b.render_original, b.cites.records = All(), search_files, draw, stop, stop, lambda *a: None
    try:
        b.main()
    except Done:
        pass
    for x in sorted({x for x in b.problems if any(re.search(rf"(^|/){re.escape(n)}(\.md|\.yaml|:)", x) for n in names)}):
        print("PROBLEM", x.replace(str(Path.home()), "~"))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Answer); server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    code = subprocess.run(["node", str(ROOT / "tools/look.mjs"), out, *(f"/wiki/{n}" for n in names), *flags], env=os.environ | {"SITE": f"http://127.0.0.1:{server.server_port}"}).returncode
finally:
    shutil.rmtree(folder, ignore_errors=True)
sys.exit(code)
