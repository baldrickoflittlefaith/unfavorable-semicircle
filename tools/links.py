#!/usr/bin/env python3
"""Check every outside link in the wiki and find a replacement for dead ones.

    python3 tools/links.py            check links not looked at yet (add --again to recheck failures)
    python3 tools/links.py --keep     find a permanent copy of every link that still works, or ask the Internet Archive to make one
    python3 tools/links.py --reasons  write down for every address without a copy why there is none. Asks nothing of the network
    python3 tools/links.py --report   list every address without a copy, with its state and the reason. Asks nothing of the network

Writes wiki/links.json: {url: {"status": ..., "archive": url or null, "checked": date or null, "copy": url or "asked" or "none", "why": the reason why there is no copy}}.
The status "not checked" stands for an address that was entered without asking the network. --again checks it.
"archive" replaces a dead link. "copy" is a spare for a link that still works, shown beside it as "saved copy".
wiki/build.py reads it: YouTube links to videos we hold open in our player, and
dead links open the Internet Archive's copy instead. Saves as it goes, so it can be stopped and rerun.
"""
import csv, datetime, html, json, re, sys, threading, time, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STORE = ROOT / "wiki/links.json"
AGENT = {"User-Agent": "Mozilla/5.0 (compatible; link-checker)"}
YT = re.compile(r"(?:youtube\.com/(?:watch\?(?:[^ ]*&)?v=|embed/|v/)|youtu\.be/)([\w-]{11})")
# Accounts known to be deleted: no need to ask.
GONE = re.compile(r"plus\.google\.com|twitter\.com/unfavorablesemi?/status|youtube\.com/channel/(UClZgZSNNQ|UCLEBJyqL1|UCEUj7apDh|UCA2j2wFhX)")
lock, last, refusal = threading.Lock(), {}, threading.Event()


def collect():
    urls = set()
    for f in [*ROOT.glob("sources/community-wiki/docs/*.md"), *ROOT.glob("wiki/pages/**/*.md")]:
        if f.stem == "withheld_1":
            continue
        for u in re.findall(r"https?://(?:[^\s()<>\"'\]]|\([^\s()<>\"]*\))+", f.read_text(encoding="utf-8", errors="replace").replace("\\", "")):
            u = html.unescape(u).rstrip(".,;:*!'")
            host = urllib.parse.urlsplit(u).hostname or ""
            if "." in host and not host.endswith("unfavorablesemicircle.com") and "/x" not in u[-2:]:
                urls.add(u)
    return sorted(urls)


def get(url, method="GET", timeout=20):
    """One polite request: at most two a second to any one site."""
    host = urllib.parse.urlsplit(url).hostname
    with lock:
        at = max(time.time(), last.get(host, 0) + .5)
        last[host] = at
    time.sleep(max(0, at - time.time()))
    parts = urllib.parse.urlsplit(url)
    safe = urllib.parse.urlunsplit((parts.scheme, parts.netloc.encode("idna").decode(), urllib.parse.quote(parts.path, safe="/%:@!$&'()*+,;=~-._"), urllib.parse.quote(parts.query, safe="=&%/:?+,;@-._~"), ""))
    return urllib.request.urlopen(urllib.request.Request(safe, headers=AGENT, method=method), timeout=timeout)


def status(url):
    if GONE.search(url):
        return "gone"
    if m := YT.search(url):   # YouTube answers 200 for deleted videos, so ask its embed service
        url = "https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v=" + m[1]
    try:
        with get(url) as r:
            home = urllib.parse.urlsplit(r.url).path in ("", "/") and urllib.parse.urlsplit(url).path not in ("", "/")
            return "moved to home page" if home else "ok"
    except urllib.error.HTTPError as e:
        if e.code in (404, 410) or (YT.search(url) or "oembed" in url) and e.code in (400, 401, 403):
            return "gone"
        return f"unclear ({e.code})"   # many live sites refuse robots
    except Exception as e:
        return "no answer" if isinstance(e, (TimeoutError, urllib.error.URLError, ConnectionError)) else f"unclear ({type(e).__name__})"


def archived(url):
    """The Internet Archive's copy nearest to 2017, when the project was active."""
    ask = "https://archive.org/wayback/available?timestamp=20170601&url=" + urllib.parse.quote(url, safe="")
    for wait in (0, 5, 20):
        if refusal.is_set():
            return "?"
        time.sleep(wait)
        try:
            with get(ask, timeout=40) as r:
                c = json.load(r).get("archived_snapshots", {}).get("closest")
            return c["url"].replace("http://", "https://", 1) if c and c.get("available") and str(c.get("status")).startswith("2") else None
        except urllib.error.HTTPError as e:
            if e.code in (401, 403, 429):   # the archive refuses: ask it nothing more in this run
                refusal.set()
                return "?"
        except Exception:
            continue
    return "?"


# Places that a saved page can't usefully copy: videos, chat, downloads and apps.
NO_COPY = re.compile(r"//([\w-]+\.)*(youtube\.com|youtu\.be|discord\.com|discordapp\.\w+|mega\.nz|archive\.org|colab\.research\.google\.com|dropbox\.com|drive\.google\.com)(/|$)")


def has_copy(v):
    return any(str(v.get(k)).startswith("http") for k in ("archive", "copy"))


def reasons(store):
    """Address -> why it has no copy: from the lists in analysis/external-links where the address stands there, or else from what kind of address it is."""
    def table(name):
        with open(ROOT / "analysis/external-links" / name, encoding="utf-8", newline="") as f:
            return {r["address"]: r for r in csv.DictReader(f, delimiter="\t")}
    waiting, looked = table("ask-to-save.tsv"), table("copies.tsv")
    videos = json.loads((ROOT / "viewer/web/manifest.json").read_text())["videos"]
    held = {m[1] for v in videos if (m := re.search(r"-([\w-]{11})\.\w+$", v["file"]))}
    dead = ("gone", "no answer", "moved to home page")

    def why(u, v):
        host, gone = urllib.parse.urlsplit(u).hostname or "", v["status"] in dead
        same = u.partition("?s=")[0]   # the same tweet, with the mark of the program that shared it
        if r := waiting.get(u) or waiting.get(same):
            return ("" if r["can be asked"] == "yes" else "The original is gone. ") + r["why there is no copy"] + (". Waiting for the owner's decision on asking the Internet Archive to save it" if r["can be asked"] == "yes" else "")
        if (r := looked.get(u)) and not r["copy"]:
            return "Needs none: " + r["what it shows, or why there is none"] if r["result"] == "needs none" else r["what it shows, or why there is none"]
        if re.search(r"USERNAME|/ID/|v=whatever|placehold|schemas\.microsoft|path=$|y\?utube|youtube\.com/watch\?v=[\w-]{1,10}$", u):
            return "No address of a page: an example, a name or a damaged address in a quoted text"
        if m := YT.search(u):
            return "A video, which this project holds" if m[1] in held else "A deleted video, of which a saved page would not hold the picture and sound" if gone else "A video, which a saved page does not hold"
        if re.search(r"(^|\.)(youtube\.com|youtu\.be|ytimg\.com)$", host):
            return "The original is gone, and no copy was found" if gone else "No copy was looked for"
        if re.search(r"(^|\.)archive\.org$", host):
            return "An archive itself"
        if re.search(r"(^|\.)(mega\.nz|dropbox\.com|drive\.google\.com)$", host) or re.search(r"/releases/download/|\.(exe|zip|7z|msi)$", u):
            return "A file to download, which a saved page does not hold"
        if host == "colab.research.google.com":
            return "A program that runs on the page, which a saved page does not hold"
        if re.search(r"(^|\.)discord(app)?\.\w+$", host):
            return "The community's Discord, which can be read only with an account"
        if v.get("copy") == "asked":
            return "The Internet Archive was asked to save it, and the result has not been looked up yet"
        if v["status"] == "no answer":
            return "The site gave no answer, and no copy was found"
        if gone:
            return "The original is gone, and no copy was found"
        return "Looked for, and no copy was found" if "copy" in v else "No copy was looked for"
    return {u: why(u, v) for u, v in store.items() if not has_copy(v)}


def keep(store, save):
    """Give every working link a permanent copy. Sends only the page's public address to the Internet Archive."""
    todo = [u for u, v in store.items() if v["status"] not in ("gone", "no answer", "moved to home page") and v.get("copy") in (None, "?", "asked") and not NO_COPY.search(u)]
    print(len(todo), "working links need a copy", flush=True)
    missing = []

    def find(u):
        old = u.replace("//www.reddit.com/", "//old.reddit.com/")   # the old layout saves far better
        a = archived(old) if old != u else None
        a = a if a and a != "?" else archived(u)
        with lock:
            store[u]["copy"] = a
            if a is None:
                missing.append(old)
            if sum("copy" in v for v in store.values()) % 20 == 0:
                save()
    with ThreadPoolExecutor(3) as pool:
        list(pool.map(find, todo))
    save()
    print(len(missing), "have no copy yet; asking for them, one every 15 seconds", flush=True)
    for u in [] if refusal.is_set() else missing:
        try:
            with get("https://web.archive.org/save/" + u, timeout=120):
                result = "asked"
        except urllib.error.HTTPError as e:
            result = f"refused ({e.code})"
            if e.code in (401, 403, 429):
                refusal.set()
        except Exception as e:
            result = type(e).__name__
        print(result, u, flush=True)
        if result == "asked":
            store[u if u in store else u.replace("//old.reddit.com/", "//www.reddit.com/")]["copy"] = "asked"   # the next run looks for it
            save()
        if refusal.is_set():
            print("The Internet Archive refused. Nothing more is asked in this run; run it again another day.")
            break
        time.sleep(15)
    print("run --keep again later to collect the new copies")


def main():
    if {"-h", "--help"} & set(sys.argv):
        return print(__doc__)
    store = json.loads(STORE.read_text()) if STORE.exists() else {}
    if "--report" in sys.argv:
        for u, why in sorted(reasons(store).items()):
            print(store[u]["status"], u, why, sep="\t")
        return
    again = "--again" in sys.argv
    todo = [u for u in collect() if u not in store or store[u]["archive"] == "?" or again and store[u]["status"] != "ok"]

    def one(u):
        s = status(u)
        a = None if s == "ok" or s.startswith("unclear") else archived(u)
        with lock:
            store[u] = {**store.get(u, {}), "status": s, "archive": a, "checked": str(datetime.date.today())}
            if len(store) % 20 == 0:
                save()

    def save():
        new = STORE.with_suffix(".new")
        new.write_text(json.dumps(dict(sorted(store.items())), indent=1, ensure_ascii=False))
        new.replace(STORE)
    if "--reasons" in sys.argv:
        found = reasons(store)
        for u, v in store.items():
            v.pop("why", None)
            if u in found:
                v["why"] = found[u]
        save()
        return print(len(found), "addresses without a copy, each with a reason")
    if "--keep" in sys.argv:
        return keep(store, save)
    print(len(todo), "links to check", flush=True)
    with ThreadPoolExecutor(8) as pool:
        list(pool.map(one, todo))
    save()
    count = {}
    for v in store.values():
        k = v["status"].split(" (")[0] + (", archived copy found" if v["archive"] and v["archive"] != "?" else "")
        count[k] = count.get(k, 0) + 1
    print(count)


if __name__ == "__main__":
    main()
