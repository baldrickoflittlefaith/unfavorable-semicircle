#!/usr/bin/env python3
"""Fetches the Reddit threads that this project read, from the Wayback Machine of the Internet Archive, and saves each as text.

    python3 tools/get_threads.py --list         shows which threads there are, how many are here, and the time needed. Fetches nothing
    python3 tools/get_threads.py                the threads that a program or a citation needs (the same as --needed)
    python3 tools/get_threads.py --all          all of them: several hours, because the requests are kept far apart
    python3 tools/get_threads.py 4gcizc 4dr4ir  single threads, by the number that stands in their Reddit address

The project's own saved copies are not published. tools/get_threads_lists/threads.tsv names each thread with its title, its
date, the address of the archived copy that was used and the SHA-256 of the text saved from it. This program fetches the
archived copy, turns it into the same text in the same place under sources/web-finds, and compares the SHA-256. The other
programs then run unchanged.

Archived copies may show comments that their authors have since deleted. Please do not republish them.

Only web.archive.org is asked, never Reddit. There is one request at a time, with a pause after each. When the archive is
busy the program waits longer, and if that does not help it stops. The same command goes on later where it stopped. A thread
that is already here is not fetched again; to have it fetched again, delete its file.

About 200 threads were first read from another copy of Reddit, which cannot be asked again. The archived copy of these gives
the same thread, but the text differs a little and some comments are often missing, so it cannot be compared by SHA-256.
Text that looks like an email address or a link to a private profile is left out, as are a few lines with private details
(tools/get_threads_lists/left-out.tsv has only their checksums).

Needs Python 3.9 or later and nothing else."""
import argparse
import csv
import datetime
import gzip
import hashlib
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LISTS = ROOT / "tools/get_threads_lists"
AGENT = "unfavorable-semicircle-thread-fetcher"            # what the archive is told
HOST = "web.archive.org"
PAUSE = 6                                                  # seconds between two requests
WAITS = 60, 300                                            # seconds to wait when the archive is busy, before it is asked again
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


class Stop(Exception):
    """The archive refuses or does not answer: the program ends."""


# ---- Asking the archive

class SameHost(urllib.request.HTTPRedirectHandler):
    """The archive may point to another of its own copies. An address anywhere else is not followed."""
    def redirect_request(self, request, file, code, message, headers, address):
        parts = urllib.parse.urlsplit(address)
        if parts.hostname != HOST:
            raise Stop(f"The archive pointed to another website ({parts.hostname}), which is not asked.")
        return super().redirect_request(request, file, code, message, headers, parts._replace(scheme="https", netloc=HOST).geturl())


opener = urllib.request.build_opener(SameHost)
last = 0.0


def fetch(address):
    """The page as text, or None if the archive does not have it."""
    global last
    if urllib.parse.urlsplit(address).hostname != HOST:
        raise Stop(f"Not an address of the archive: {address}")
    for wait in (*WAITS, None):
        time.sleep(max(0, last + PAUSE - time.monotonic()))
        try:
            with opener.open(urllib.request.Request(address, headers={"User-Agent": AGENT}), timeout=90) as answer:
                data = answer.read()
            if data[:2] == b"\x1f\x8b":
                data = gzip.decompress(data)
            if b"Temporarily Offline" not in data[:400]:
                return data.decode("utf-8", "replace")
            problem = "is temporarily offline"
        except urllib.error.HTTPError as error:
            if error.code in (404, 410):
                return None
            if error.code != 429 and error.code < 500:
                raise Stop(f"The archive refused the request (error {error.code}).") from None
            problem = "asks for fewer requests (error 429)" if error.code == 429 else f"is busy or offline (error {error.code})"
            asked = error.headers.get("Retry-After") or ""
            if wait and asked.isdigit():
                wait = max(wait, int(asked))
                if wait > 1800:
                    raise Stop(f"The archive asks to wait {wait // 60} minutes.") from None
        except (OSError, EOFError) as error:               # no connection, broken off, or too slow
            problem = f"did not answer ({getattr(error, 'reason', None) or error or type(error).__name__})"
        finally:
            last = time.monotonic()
        if wait is None:
            raise Stop(f"The archive {problem}, also after a longer wait.")
        print(f"    The archive {problem}. Waiting {wait} seconds.", flush=True)
        time.sleep(wait)


# ---- From the page to text. Reddit has had three layouts since 2016, and the archive has pages of each

def strip(page):
    """The page without its programs, drawings and styles. The data of the layout of 2018 to 2022 is kept, in front."""
    data = re.search(r"window\.___r\s*=\s*(\{.*?\});</script>", page, re.S)
    return (f"<!--R-->{data[1]}<!--/R-->" if data else "") + re.sub(r"<(script|style|svg)\b[\s\S]*?</\1>", "", page)


def text(x):
    def link(m):
        plain = m[1] in m[2] or m[1].startswith(("/user/", "/u/")) or "/user/" in m[1]
        return m[2] if plain else f"{m[2]} <{m[1]}>"
    x = re.sub(r'<a [^>]*?href="([^"]*)"[^>]*>([\s\S]*?)</a>', link, x)
    x = re.sub(r"<(br|/p|/li|/div|/h\d|/pre)[^>]*>", "\n", x)
    x = html.unescape(re.sub(r"<[^>]+>", "", x))
    return re.sub(r"\n\s*\n+", "\n", re.sub(r"[ \t]+", " ", x)).strip()


def value(tag, name):
    m = re.search(r"\b" + name + r'="([^"]*)"', tag)
    return html.unescape(m[1]) if m else ""


def newest_layout(page, comments):
    """The layout since 2023, with the comments on a page of their own."""
    m = re.search(r"<shreddit-post\s[^>]*>", page)
    if not m or "comment-count" not in m[0]:
        return None
    tag, body = m[0], page[m.end():page.find("</shreddit-post>", m.end())]
    words = re.search(r'<div[^>]*slot="text-body"[^>]*>([\s\S]*)', body)
    flair = re.search(r"<shreddit-post-flair[^>]*>([\s\S]*?)</shreddit-post-flair>", body)
    media = re.findall(r'(?:src|href)="(https?://(?:i\.redd\.it|preview\.redd\.it|v\.redd\.it|i\.imgur|external-preview)[^"]*)"', body)
    source, found = comments or page, []
    tags = list(re.finditer(r"<shreddit-comment\s[^>]*>", source))
    for t, after in zip(tags, [*(t.start() for t in tags[1:]), len(source)]):
        part = source[t.end():after]
        said = re.search(r'<div[^>]*(?:slot="comment"|id="[^"]*-comment-rtjson-content")[^>]*>([\s\S]*?)'
                         r'(?:<shreddit-comment-action-row|<div[^>]*slot="actionRow"|$)', part)
        when = re.search(r'<time[^>]*datetime="([^"]*)"', part)
        found.append((int(value(t[0], "depth") or 0), value(t[0], "author"), value(t[0], "score"),
                      (value(t[0], "created") or (when[1] if when else ""))[:19], text(said[1] if said else part)))
    return dict(title=value(tag, "post-title"), author=value(tag, "author"), time=value(tag, "created-timestamp")[:19],
                score=value(tag, "score"), flair=text(flair[1]) if flair else "", link=value(tag, "content-href"),
                media=sorted({html.unescape(x) for x in media}), body=text(words[1]) if words else "",
                count=value(tag, "comment-count"), comments=found)


def rich(node):
    """The words of a text that is stored as a tree."""
    if isinstance(node, list):
        return "".join(map(rich, node))
    if not isinstance(node, dict):
        return ""
    kind, inside = node.get("e"), rich(node["c"]) if isinstance(node.get("c"), list) else ""
    if kind in ("text", "raw"):
        return node.get("t", "")
    if kind == "link":
        return f"{node.get('t', '')} <{node.get('u', '')}>" if node.get("t") != node.get("u") else node.get("u", "")
    if kind == "br":
        return "\n"
    if kind in ("par", "li", "h", "code", "tc"):
        return (inside or node.get("t", "")) + "\n"
    if kind in ("img", "gif", "video"):
        return f"[media {node.get('id', '')}]"
    return inside + "".join(rich(node[k]) for k in ("h", "b") if isinstance(node.get(k), list))


def content(media):
    media = media or {}
    tree = media.get("richtextContent") or {}
    words = rich(tree.get("document", [])) if tree else media.get("markdownContent", "") or ""
    files = [html.unescape(u) for v in (media.get("mediaMetadata") or {}).values()
             if (u := (v.get("s") or {}).get("u") or (v.get("s") or {}).get("gif"))]
    if isinstance(media.get("content"), str) and media["content"].startswith("http"):
        files.append(media["content"])
    return words.strip(), files


def day(seconds):
    seconds = seconds / 1000 if seconds and seconds > 1e11 else seconds
    return datetime.datetime.fromtimestamp(seconds, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S") if seconds else ""


def middle_layout(page, thread):
    """The layout of 2018 to 2022, whose pages carry their data in one block."""
    if not page.startswith("<!--R-->"):
        return None
    data = json.loads(page[8:page.index("<!--/R-->")])
    post = data["posts"]["models"].get("t3_" + thread)
    if not post:
        return None
    body, media = content(post.get("media"))
    mine = {k: v for k, v in data.get("comments", {}).get("models", {}).items() if v.get("postId") == "t3_" + thread}
    answers, found = {}, []
    for v in mine.values():
        answers.setdefault(v.get("parentId") if v.get("parentId") in mine else None, []).append(v)

    def walk(parent, depth):
        for v in sorted(answers.get(parent, []), key=lambda v: v.get("created", 0)):
            words, files = content(v.get("media"))
            found.append((depth, v.get("author", "[deleted]"), v.get("score", ""), day(v.get("created", 0)),
                          words + "".join(f" <{x}>" for x in files)))
            walk(v["id"], depth + 1)
    walk(None, 0)
    return dict(title=post.get("title", ""), author=post.get("author", ""), time=day(post.get("created", 0)),
                score=post.get("score", ""), flair=" ".join(f.get("text", "") for f in post.get("flair") or []),
                link=(post.get("source") or {}).get("url") or post.get("permalink", ""), media=media, body=body,
                count=str(post.get("numComments", "")), comments=found)


class Old(HTMLParser):
    """The layout of 2016, in which every post and comment is a box named "thing"."""
    EMPTY = {"br", "img", "input", "meta", "link", "hr", "area", "base", "col", "embed", "source", "wbr", "param", "track"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.open, self.things, self.post, self.words, self.line = [], [], {}, None, None

    def handle_starttag(self, tag, given):
        given = dict(given)
        names = (given.get("class") or "").split()
        if self.words is not None:
            if tag == "a" and given.get("href"):
                self.words["links"].append(given["href"])
            if tag in ("br", "li", "p"):
                self.words["text"].append("\n")
        if tag in self.EMPTY:
            return
        item = {"tag": tag}
        kind = tag == "div" and "thing" in names and ("comment" if "comment" in names else "link" if "link" in names else None)
        if kind:
            depth = sum(x.get("thing", {}).get("type") == "comment" for x in self.open)
            item["thing"] = {"type": kind, "author": given.get("data-author", ""), "url": given.get("data-url", ""), "score": "",
                             "time": "", "text": "", "depth": depth, "id": given.get("data-fullname", "")}
            self.things.append(item["thing"])
        now = item.get("thing") or next((x["thing"] for x in reversed(self.open) if "thing" in x), None)
        if now and tag == "span" and "score" in names and "unvoted" in names:
            self.line, item["line"] = (now, "score", []), True
        if now and tag == "time" and not now["time"]:
            now["time"] = given.get("datetime", "")[:19]
        if tag == "a" and "title" in names and not self.post.get("title") and self.line is None:
            self.line, item["line"] = (self.post, "title", []), True
        if tag == "div" and "md" in names and now is not None and self.words is None and not now["text"]:
            self.words = {"thing": now, "text": [], "links": [], "depth": len(self.open)}
        self.open.append(item)

    def handle_endtag(self, tag):
        if tag in self.EMPTY:
            return
        for k in range(len(self.open) - 1, -1, -1):
            if self.open[k]["tag"] == tag:
                for x in self.open[k:]:
                    if x.get("line") and self.line:
                        owner, key, words = self.line
                        owner[key], self.line = "".join(words).strip(), None
                del self.open[k:]
                break
        if self.words and len(self.open) <= self.words["depth"]:
            words = re.sub(r"\n\s*\n+", "\n", "".join(self.words["text"])).strip()
            self.words["thing"]["text"] = words + "".join(f" <{x}>" for x in self.words["links"] if x not in words)
            self.words = None

    def handle_data(self, data):
        if self.words is not None:
            self.words["text"].append(data)
        if self.line:
            self.line[2].append(data)


def oldest_layout(page, thread):
    if "commentarea" not in page:
        return None
    old = Old()
    old.feed(page)
    posts = [t for t in old.things if t["type"] == "link"]
    post = next((t for t in posts if t["id"] == "t3_" + thread), posts[0] if posts else {})
    title = re.search(r"<title>([\s\S]*?)</title>", page)
    return dict(title=old.post.get("title") or (html.unescape(title[1]).split(" : ")[0] if title else ""),
                author=post.get("author", ""), time=post.get("time", ""), score=post.get("score", ""), flair="",
                link=post.get("url", ""), media=[], body=post.get("text", ""), count="?",
                comments=[(t["depth"], t["author"] or "[deleted]", t["score"].split()[0] if t["score"] else "", t["time"], t["text"])
                          for t in old.things if t["type"] == "comment"])


def bare_text(page, thread, address):
    """For the few pages of early 2018 that fit none of the three: the words of the page, one below the other."""
    x = re.sub(r"<(script|style)[\s\S]*?</\1>", " ", page)
    x = html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"<(/p|br|/div|/h\d)[^>]*>", "\n", x)))
    x = re.sub(r"\n\s*\n+", "\n", x)
    begin, end = x.find("Posted byu/"), x.find("Community Details")
    return f"# {thread} (page text, 2018 layout)\n\nSource: {address}\n\n{x[begin:end]}" if 0 <= begin < end else None


# ---- The form in which the project saved the text

BUTTONS = {"Reply", "reply", "Report", "report", "share", "Share", "Save", "save", "•", "more reply", "more replies", "Read more"}


def clean(x, left_out):
    """Without the words of buttons, email addresses, links to private profiles, and the lines of left-out.tsv."""
    out, author = [], None
    for line in x.split("\n"):
        m = re.match(r" *- \*\*.*?\*\* · u/(\S+)", line)
        if m:
            author = m[1]
            out.append(line.rstrip(" ·"))
            continue
        words = line.strip()
        if author and (words in BUTTONS or words == author):
            continue
        if hashlib.sha256(words.encode()).hexdigest() in left_out:
            line = re.match(" *", line)[0] + "[line left out: private details]"
        line = re.sub(r"[\w.+-]+@[\w-]+\.[\w.]+", "[email left out]", line)
        line = re.sub(r"\(?https?://(m\.|www\.)?facebook\.com/profile[^\s)\]>]*\)?", "[profile link left out]", line)
        out.append(line.rstrip())
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).rstrip() + "\n"


def short_date(when):
    return f"{MONTHS[int(when[5:7]) - 1]} {when[8:10]} '{when[2:4]}" if when else ""


def write_text(row, post, got_comments, left_out):
    """form of the list: "threads" and "wayback" are two forms of the archived text, "mirror" that of the other copy of Reddit."""
    form, found, count = row["form"], post["comments"], post["count"]
    bold = "" if form == "wayback" else "**"
    date = short_date if form == "mirror" else lambda when: when
    if form == "mirror":
        head = f"r/UnfavorableSemicircle · u/{post['author']} · {date(post['time'])}"
        head += f" · **{post['score']}** points" if post["score"] != "" else ""
        head += f" · flair: {post['flair']}" if post["flair"] else ""
    else:
        head = f"r/UnfavorableSemicircle · u/{post['author']} · {post['time']} · {post['score']} points · flair: {post['flair']}"
    out = [f"# {post['title']}", "", head, f"Source: {row['page']}", f"Link: {post['link']}"]
    out += [f"Media: {x}" for x in post["media"]] + ["", post["body"], ""]
    if found:
        out += [f"## Comments ({len(found)} saved of {count})", *([f"Source: {row['comments']}"] if got_comments else []), ""]
        for depth, author, score, when, words in found:
            space = "    " * depth
            out.append(f"{space}- {bold}{score}{bold} · u/{author} · {date(when)}\n" + "\n".join(f"{space}  {x}" for x in words.split("\n")) + "\n")
    elif count == "0":
        out.append("## Comments (0)")
    else:
        out.append(f"## Comments (none saved of {count}{': ERR404' if form == 'wayback' and not got_comments else ''})")
    x = "\n".join(out) + "\n"
    return x if form == "wayback" else clean(x, left_out)


def convert(row, page, comments, left_out):
    """The text of one thread, or None if the page does not show it."""
    if row["form"] == "html":
        return page if f"t3_{row['id']}" in page or "commentarea" in page else None
    page, comments = strip(page), strip(comments) if comments else None
    # In the form "wayback" only the page with the comments counted, not those that stand on the first page
    post = newest_layout(page, comments or (" " if row["form"] == "wayback" else None)) or middle_layout(page, row["id"]) or oldest_layout(page, row["id"])
    if post:
        return write_text(row, post, comments is not None, left_out)
    bare = bare_text(page, row["id"], row["page"])
    return clean(bare, left_out) if bare else None


# ---- The program

def table(name):
    path = LISTS / name
    if not path.is_file():
        sys.exit(f"The list {path} is missing. It belongs to this program.")
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file, delimiter="\t", quoting=csv.QUOTE_NONE))


def checksum(data):
    return hashlib.sha256(data).hexdigest()


def compare(row, data):
    if row["form"] == "mirror":
        return "identical" if checksum(data) == row["sha256"] else "other form"
    return "identical" if checksum(data) == row["sha256"] else "differs"


WORDS = {"identical": "identical to the saved form", "differs": "DIFFERS from the saved form",
         "other form": "from the archive; the saved form came from another copy of Reddit"}


def time_text(rows):
    requests = sum(1 + bool(r["comments"]) for r in rows)
    minutes = requests * 12 / 60                           # as measured: the archive often takes some seconds to answer
    return f"{requests} requests, about {max(2, minutes):.0f} minutes" if minutes < 90 else f"{requests} requests, about {minutes / 60:.0f} hours"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    choice = parser.add_mutually_exclusive_group()
    choice.add_argument("--needed", action="store_true", help="the threads that a program or a citation needs (this is the default)")
    choice.add_argument("--all", action="store_true", help="all threads")
    parser.add_argument("--list", action="store_true", help="only show the chosen threads")
    parser.add_argument("thread", nargs="*", help="the number of a thread, such as 4gcizc")
    given = parser.parse_args()
    if given.thread and (given.all or given.needed):
        parser.error("give either numbers of threads, or --all or --needed")
    rows = table("threads.tsv")
    left_out = {r["sha256"] for r in table("left-out.tsv")}
    if given.thread:
        wanted = [t.lower() for t in given.thread]
        if unknown := sorted(set(wanted) - {r["id"] for r in rows}):
            sys.exit(f"Not in the list {LISTS / 'threads.tsv'}: {', '.join(unknown)}")
        rows = [r for r in rows if r["id"] in wanted]
    elif not given.all:
        rows = [r for r in rows if r["needed_by"]]
    here = [r for r in rows if (ROOT / r["file"]).is_file()]
    missing = [r for r in rows if not (ROOT / r["file"]).is_file()]
    without = [r for r in missing if not r["page"]]
    missing = [r for r in missing if r["page"]]
    if given.list:
        for r in rows:
            state = "here" if r in here else "not archived" if not r["page"] else "to fetch"
            print(f"{r['id']:8} {r['date']:10} {state:13}{r['title'][:80]}" + (f"  [{r['needed_by']}]" if r["needed_by"] else ""))
    results = {}
    for r in here:
        results.setdefault(compare(r, (ROOT / r["file"]).read_bytes()), []).append(r["id"])
    print(f"{len(rows)} files chosen: {len(here)} are here, {len(missing)} to fetch{f' ({time_text(missing)})' if missing else ''}, "
          f"{len(without)} not in the archive.", flush=True)
    if here:
        print("Of those here: " + ", ".join(f"{len(v)} {WORDS[k]}" for k, v in results.items()) + ".")
    if without:
        print("No archived copy is known of: " + ", ".join(r["id"] for r in without) + ". The list has the Reddit address.")
    if given.list or not missing:
        return 0
    print("Archived copies may show comments that their authors have since deleted. Please do not republish them.\n", flush=True)
    new, problem, before = {}, None, (None, None)
    try:
        for k, r in enumerate(missing, 1):
            page = before[1] if before[0] == r["page"] else fetch(r["page"])   # two files may come from one page
            before = r["page"], page
            comments = fetch(r["comments"]) if page and r["comments"] else None
            words = convert(r, page, comments, left_out) if page else None
            if words is None:
                result = "NOT SAVED: the archive " + ("does not have this copy" if page is None else "gave a page without the thread")
                new.setdefault("not saved", []).append(r["id"])
            else:
                data, path = words.encode("utf-8"), ROOT / r["file"]
                path.parent.mkdir(parents=True, exist_ok=True)
                part = path.with_name(path.name + ".part")
                part.write_bytes(data)
                os.replace(part, path)
                kind = compare(r, data)
                new.setdefault(kind, []).append(r["id"])
                result = WORDS[kind]
                if r["comments"] and comments is None and kind != "identical":
                    result += " (the archive did not give the page with its comments)"
                elif kind != "identical" and (m := re.search(r"^## Comments \((\d+) saved of (\S+)\)", words, re.M)):
                    result += f" ({m[1]} of {m[2]} comments)"
            print(f"{k:4} of {len(missing)}  {r['id']:8} {r['title'][:50]:50}  {result}", flush=True)
    except Stop as stop:
        problem = str(stop)
    except KeyboardInterrupt:
        problem = "Stopped by hand."
    except OSError as error:
        problem = f"A file could not be written: {error}"
    print("\nFetched: " + (", ".join(f"{len(v)} {WORDS.get(k, k)}" for k, v in new.items()) or "nothing") + ".")
    for kind in ("differs", "not saved"):
        if kind in new:
            print(f"{WORDS.get(kind, kind).capitalize()}: {', '.join(new[kind])}")
    if problem:
        print(f"STOPPED. {problem}\n{len(missing) - sum(map(len, new.values()))} threads are left. The same command goes on from here; "
              "after a refusal, wait some hours first.")
        return 2
    return 1 if "not saved" in new else 0


if __name__ == "__main__":
    sys.exit(main())
