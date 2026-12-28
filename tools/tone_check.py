#!/usr/bin/env python3
"""Compares a page with its last commit and lists the facts that a rewording may have changed.

    python3 -B tools/tone_check.py lock second-channel/harvest       pages of the wiki, by name
    python3 -B tools/tone_check.py wiki/gallery.yaml README.md       any other text file, by path
    python3 -B tools/tone_check.py lock --rev HEAD~2                 an older commit in place of the last
    python3 -B tools/tone_check.py lock --base FOLDER                a copy saved before the work, FOLDER/first-channel/lock.md.
                                                                     Use it when others have changed the page since the last commit
    python3 -B tools/tone_check.py lock --words                      also the words of scope (all, only, about, not ...)

Each kind of thing is counted in both versions:
    link       targets of [[...]], (...) and of the ::image, ::video ... lines, and every full web address
    anchor     addresses of headings, folded blocks and spans
    field      lines of the header, without title, summary and shows
    quotation  text between double quotation marks, in a > line or in `code`
    date       a day, month or year
    number     figures, signs and units of percent included, and number words from two upward
    name       words with a capital inside a sentence, and handles of the community in lower case
    certainty  proven, likely, unknown, disputed, not excluded ...
    scope      with --words: all, every, only, none, about, at most, nearly, not ...

LOST means fewer in the new version than in the old, ADDED more, and MOVED that the number is the same but
the place is not: the thing left one paragraph and appears in another. ORDER means that a paragraph has
the same numbers in another order, so that two may have been exchanged. The line numbers are those of the
old version (LOST, MOVED from) and the new (ADDED, MOVED to, ORDER). A lost link that is linked elsewhere on the
page is still listed. Nothing here is an error by itself: whoever rewrites the page explains each line.
The program does not see a sentence whose facts are all present and whose sense has changed. That takes reading.
"""
import argparse, difflib, html, re, subprocess, sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "wiki/pages"
UNITS = "two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS = "twenty thirty forty fifty sixty seventy eighty ninety".split()
WORDNUM = rf"(?:{'|'.join(TENS)})-(?:one|{'|'.join(UNITS[:8])})|{'|'.join(UNITS + TENS)}|hundreds?|thousands?|millions?|billions?|half|halves|quarters?|thirds?|once|twice"
MONTH = "January|February|March|April|May|June|July|August|September|October|November|December"
CERTAIN = (r"not (?:excluded|proven|confirmed|settled|shown|known|tested|decided)|very likely|very probably|likely|probably|"
           r"proven|proved|proof|possible|possibly|unknown|undecided|uncertain|disputed|reported|unlikely|untested|"
           r"not identified|unidentified|excludes?|excluded|perhaps|may|might|could|cannot")
SCOPE = (r"at most|at least|about|nearly|almost|mostly|most|roughly|approximately|exactly|only|all|every|each|none|never|always|any|"
         r"nobody|nothing|no|not|without|except|apart from|some|many|few|several|more than|less than|fewer than|or more|or less|up to")


def handles():
    """Names of community members written in lower case, from the page of credits."""
    t = (PAGES / "research/credits.md").read_text()
    found = set(re.findall(r"^\|\s*\**([a-z][\w-]{3,})\**\s*(?:\([^)]*\)\s*)?\|", t, re.M))
    return found | {"mnat", "piecat", "tomasfra", "extra", "noxxy", "tukkek"}


def slug(t):
    t = html.unescape(re.sub(r"<[^>]+>", "", plain(t)))
    return re.sub(r"[\s-]+", "-", re.sub(r"[^\w\s-]", "", t.lower())).strip("-")


def plain(t):
    t = re.sub(r"\[\[([^\]|]*)\|([^\]]*)\]\]", r"\2", t)
    t = re.sub(r"\[\[([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"!?\[([^\]]*)\]\([^)\s]*\)", r"\1", t)
    return t


def things(line, head, sub):
    """The countable things of one line, by kind."""
    out = defaultdict(list)
    if head and line.strip() and not re.match(r"(title|summary|shows|menu):", line):
        out["field"].append(line.strip()); return out
    s = line.strip()
    if head:
        s = s.partition(":")[2].strip().removeprefix('"').removesuffix('"').replace('\\"', '"')
    out["anchor"] += re.findall(r'id="([^"]+)"', s)
    m = re.match(r"(#+)\s+(.*)", s)
    if m:
        out["anchor"].append(slug(m[2]))
    m = re.search(r"<summary>(.*?)</summary>", s)
    if m:
        out["anchor"].append("fold-" + slug(m[1])[:60])
    out["link"] += [x.split("|")[0] for x in re.findall(r"\[\[([^\]]+)\]\]", s)]
    out["link"] += re.findall(r"\]\(([^)\s]+)\)", s) + re.findall(r"(?<!\()https?://[^\s)|>\"]+", s)
    m = re.match(r"::(\w+)\s+([^|]+)", s)
    if m:
        out["link"].append(f"::{m[1]} {m[2].strip()}")
        s = s[m.end():]
    if s.startswith(">"):
        out["quotation"].append(plain(s.strip("> ")))
    t = re.sub(r"<[^>]+>", " ", plain(s)).replace("**", "").replace("*", "")
    t = re.sub(r"https?://\S+", " ", t)
    for q in re.findall(r"`([^`]+)`|“([^”]+)”|\"([^\"]+)\"", t):
        out["quotation"].append(next(x for x in q if x).strip(" ,.").lower())
    t = re.sub(r"`[^`]*`", " ", t)
    out["number"] += re.findall(r"\{count:[^}]+\}", t)
    t = re.sub(r"\{count:[^}]+\}", " ", t)
    dates = rf"(?:\d{{1,2}} )?(?:{MONTH})(?: \d{{1,2}}(?!\d)(?:, \d{{4}})?| \d{{4}})?|(?<![\d.,])20[012]\d(?![\d,]|\.\d)"
    out["date"] += [d for d in re.findall(dates, t) if d not in ("May", "March")]
    t = re.sub(dates, lambda m: m[0] if m[0] in ("May", "March") else " DATE ", t)
    t2 = t
    for w in re.findall(rf"\b(?:{CERTAIN})\b", t2, re.I):
        out["certainty"].append(w.lower())
    out["number"] += [x.rstrip(".,:") for x in re.findall(r"[−+]?\d[\d.,:]*(?: ?(?:%|°))?", t)]
    out["number"] += [w.lower() for w in re.findall(rf"\b(?:{WORDNUM})\b", t, re.I)]
    if sub["words"]:
        out["scope"] += [w.lower() for w in re.findall(rf"\b(?:{SCOPE})\b", t, re.I)]
    for m in re.finditer(r"[^\W\d_♐⊕][\w'’+-]*|[♐⊕]\w+", t):
        w = re.sub(r"['’]s?$", "", m[0])
        if w == "DATE" or len(w) < 2:
            continue
        begin = not re.search(r"[\w,;)'’%] *$|[\"”] +$", t[:m.start()])
        if w in sub["handles"] or re.search(r"[A-Z♐⊕]", w[1:]) or w[0] in "♐⊕":
            out["name"].append(w)
        elif w[0].isupper() and (not begin or w in sub["seen"]):
            out["name"].append(w)
    return out


def read(text, sub):
    lines, rows, head = text.split("\n"), [], False
    style = False
    for i, l in enumerate(lines):
        if l == "---" and (i == 0 or head):
            head = not head; continue
        style = style or "<style" in l
        if style:
            style = "</style>" not in l; continue
        if l.strip():
            rows.append((i + 1, l, things(l, head, sub)))
    return rows


def pair(old, new):
    """Lines of the old version matched with lines of the new, in order."""
    out, a, b = {}, [r[1] for r in old], [r[1] for r in new]
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal":
            out.update(zip(range(i1, i2), range(j1, j2))); continue
        j = j1
        for i in range(i1, i2):
            wi = set(re.findall(r"\w+", a[i].lower()))
            block = a[i].split("|")[0].strip() if a[i].startswith("::") else None
            best = next((k for k in range(j, j2) if block and b[k].split("|")[0].strip() == block), None)
            if best is not None:
                out[i] = best; j = best + 1; continue
            best = max(range(j, j2), default=None, key=lambda k: len(wi & (w := set(re.findall(r"\w+", b[k].lower())))) / (len(wi | w) or 1))
            if best is not None:
                wk = set(re.findall(r"\w+", b[best].lower()))
                if len(wi & wk) / (len(wi | wk) or 1) > 0.25:
                    out[i] = best; j = best + 1
    return out


def compare(name, before, after, words):
    seen = set(re.findall(r"(?<=[a-z,;] )[A-Z][\w-]+", plain(before + "\n" + after)))
    sub = {"handles": handles(), "seen": seen, "words": words}
    old, new = read(before, sub), read(after, sub)
    print(f"== {name}: {len(re.findall(r'[A-Za-z]+', before))} words before, {len(re.findall(r'[A-Za-z]+', after))} after")
    match, n = pair(old, new), 0
    back = {j: i for i, j in match.items()}
    for kind in ["link", "anchor", "field", "quotation", "date", "number", "name", "certainty"] + ["scope"] * words:
        gone, come = defaultdict(list), defaultdict(list)
        for i, (line, _, t) in enumerate(old):
            for x, c in (Counter(t[kind]) - Counter(new[match[i]][2][kind] if i in match else [])).items():
                gone[x] += [line] * c
        for j, (line, _, t) in enumerate(new):
            for x, c in (Counter(t[kind]) - Counter(old[back[j]][2][kind] if j in back else [])).items():
                come[x] += [line] * c
        for x in sorted(set(gone) | set(come), key=lambda x: (gone[x] + come[x])[0]):
            g, c = gone[x], come[x]
            both = min(len(g), len(c))
            for k in range(both):
                print(f"  MOVED  {kind:10}{x}   {g[k]} -> {c[k]}"); n += 1
            if g[both:]:
                print(f"  LOST   {kind:10}{x}   {', '.join(map(str, g[both:]))}"); n += 1
            if c[both:]:
                print(f"  ADDED  {kind:10}{x}   {', '.join(map(str, c[both:]))}"); n += 1
    for i, j in match.items():
        a, b = old[i][2]["number"], new[j][2]["number"]
        if a != b and Counter(a) == Counter(b):
            print(f"  ORDER  number    {' '.join(a)}  is now  {' '.join(b)}   {new[j][0]}"); n += 1
    print(f"  {n} lines to explain")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pages", nargs="+")
    ap.add_argument("--rev", default="HEAD")
    ap.add_argument("--base")
    ap.add_argument("--words", action="store_true")
    a = ap.parse_args()
    for p in a.pages:
        q = p.removesuffix(".md")
        files = [f for f in PAGES.rglob("*.md") if q in (f.stem, str(f.relative_to(PAGES))[:-3])] if not (ROOT / p).is_file() else [ROOT / p]
        if len(files) != 1:
            sys.exit(f"{p}: {len(files)} files with this name")
        f = files[0]
        if a.base:
            before = (Path(a.base) / (f.relative_to(PAGES) if PAGES in f.parents else f.relative_to(ROOT))).read_text()
        else:
            r = subprocess.run(["git", "-C", ROOT, "show", f"{a.rev}:{f.relative_to(ROOT)}"], capture_output=True, text=True)
            if r.returncode:
                sys.exit(f"{p}: not in {a.rev}")
            before = r.stdout
        compare(str(f.relative_to(ROOT)), before, f.read_text(), a.words)


if __name__ == "__main__":
    main()
