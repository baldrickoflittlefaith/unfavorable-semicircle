"""Other names: an address and a word for the search for each name in the "names:" lines of the pages and in names.yaml. STYLE.md, "Other names", has the rules.

A name becomes an address by build.slug(): "Who made it?" is /wiki/who-made-it. The page there sends the reader on, as an old address ("was:") does.
Other letters of one name need no line: the server (viewer/main.go, spelled) and the page "Address not found" (assets/lost.js) apply the same rule to what was typed.
"""
import re
from urllib.parse import quote

import yaml

TAKEN = {"all", "activity", "not-found", "index"}   # addresses of the builder


def split(line):
    """"longest video?sort=-length#the-table" -> the name, and what follows the address of the page."""
    m = re.fullmatch(r"([^?#]+)([?#]\S+)?", str(line).strip())
    return (m[1].strip(), m[2] or "") if m else (str(line), None)


def read(b):
    """Fill b.other: address -> (the name, where it leads, the title there, the page that owns it or None)."""
    b.other = {}
    listed = yaml.safe_load((b.HERE / "names.yaml").read_text(encoding="utf-8"))
    say = b.problems.append
    def put(name, to, title, page, where):
        a = b.slug(name)
        if not a: say(f'{where}: the name "{name}" has no letter or digit for an address')
        elif a in b.pages: say(f'{where}: the name "{name}" is the address of the page {a} already')
        elif a in b.moved: say(f'{where}: the name "{name}" is an old address, in "was:" of {b.moved[a]}')
        elif a in TAKEN or a in [s for s, *_ in b.SECTIONS]: say(f'{where}: the name "{name}" is an address of the builder')
        elif a in b.other: say(f'{where}: the name "{name}" is given to {b.other[a][1]} already')
        else: b.other[a] = (name, to, title, page)
    for p in b.pages.values():
        if not isinstance(p.get("names") or [], list):
            say(f'{p["file"].name}: names is a list in [ ]'); continue
        for line in p.get("names") or []:
            name, tail = split(line)
            if tail is None: say(f'{p["file"].name}: names: "{line}" is not a name, or a name with #section or ?view behind it')
            else: put(name, p["slug"] + tail, p["title"], p["slug"], p["file"].name)
    for name, to in (listed.get("other") or {}).items():
        put(str(name), to[0], to[1], None, "names.yaml")
    for name in listed.get("several") or []:
        put(str(name), f"all?search={quote(str(name))}", f"the search for “{name}”", None, "names.yaml")


def words(b, page):
    """For the search: the names of a page, and those that lead to a part of it."""
    mine = [(name, to) for name, to, _, owner in b.other.values() if owner == page]
    return [name.lower() for name, _ in mine], {re.sub(r"[^\w]|_", "", name.lower()): to[len(page):] for name, to in mine if to != page}


def write(b):
    for a, (_, to, title, _) in b.other.items():
        b.write(f"/wiki/{a}", b.forward(to, title))


def check(b, ids):
    """A name that leads to a section needs that section."""
    for name, to, _, page in b.other.values():
        part = to.partition("#")[2]
        if page and part and part not in ids[page]: b.problems.append(f'{page}: the name "{name}" leads to a heading that is not there, #{part}')
