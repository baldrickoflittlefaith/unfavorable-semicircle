"""Checks of numbers and names that were written by hand, run by build.py on every build. Each returns or adds lines "page:line: what is wrong".

fill()       replaces {count:log} and the like by the number, so that it cannot be wrong
folds()      "11 questions" in a folded heading, against the rows of the table inside
log_index()  the list of all tests, test-log.md, against the log pages: complete, in the same order, under the same subjects
log_table()  analysis/reconcile/entries.tsv and the saved output of count.py, against the log pages
attributes() a tag inside the text of a picture, a title or a label, which a screen reader would read aloud
nesting()    tags of a page that are closed in the wrong order, which moves the rest of the page out of its column
signs()      the invisible sign U+FE0E after ♐ inside a command, a file name or an address, where it makes a copied command fail
addresses()  a link to another site that ends with a parenthesis or a sign of the sentence around it
composite()  a page that explains again what a composite is, which stands on the page Composites only
grades()     wiki/grades.tsv: a result whose grade on an overview differs from the grade on the page of its video
private()    words that must not be published. They stand in a list outside the project, and are never printed
"""
import csv, html, io, os, re, subprocess, sys
from collections import Counter
from functools import cache
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOGS = ROOT / "wiki/pages/research"
TABLE = ROOT / "analysis/reconcile/entries.tsv"
WORDS = Path.home() / ".local/share/ufsc-publish/private-words.txt"   # one word or path a line. "#" starts a comment
DECISIONS = {"unaffected", "needs words or numbers", "run again", "dead end reopened", "run again since"}
NUMBERS = {w: n for n, w in enumerate("two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty".split(), 2)}
COUNTED = "rows|questions|findings|attempts|entries|searches|tests"   # "9 tests" at the start of a folded heading, or after a colon, counts what is inside

EXPLAINED = [   # wordings of the explanation. [^.|] keeps a match inside one sentence or table cell
    r"\bcomposite is (a|one|the) picture",
    r"\b(frame|video|clip)s?\b[^.|]{0,60} (to|into|as|becomes?) (one|a|a single) (\w+ )?pixel\b",   # each frame is reduced to one colored pixel
    r"\btaking (one|a) pixel (from|of) each",
    r"\bpixels\b[^.|]{0,60} out in rows",   # are laid out in rows, laying the pixels out in rows
    r"\bin rows(?! of)[^.|]{0,60} (form|make|give)s? (a|one|the) picture",
    r"\blike (words|letters|text|writing) on a page|laid out like text",
    r"\bleft to right and (from )?top to bottom",
    r"\bpixel[^.|]{0,20} (usually|often|tends to) resembles? the (one|pixel) (directly )?above",   # why the row length can be measured
]
MAY_EXPLAIN = {   # page: why it may use these wordings
    "composites": "holds the full explanation, to which the others link",
    "words": "the glossary, one line for each term",
    "home": "one short phrase and the approved caption, for somebody who opens no other page",
    "how-it-was-made": "follows one pixel from the picture into the video, the way opposite to the explanation",
    "decoding": "carries out each step on real data",
    "original-series": "one short phrase in the caption of a picture that shows every video",
    "original-series-seasons": "one short phrase in the opening and one caption, for somebody who opens no other page",
}


@cache   # each file is read once a build, so that somebody else's edit during the build is not seen by halves
def read(f):
    return f.read_text(encoding="utf-8")


class Tags(HTMLParser):
    """The first tag that is closed in the wrong order."""
    ALONE = {"img", "br", "hr", "input", "link", "meta", "source", "wbr", "track", "col"}
    OPEN_ENDED = {"p", "li", "td", "th", "tr", "tbody", "thead", "option", "dt", "dd"}   # HTML allows these to stay open

    def __init__(self):
        super().__init__()
        self.open, self.wrong = [], None

    def handle_starttag(self, name, _):
        if name not in self.ALONE:
            self.open.append(name)

    def handle_startendtag(self, name, _):
        pass

    def handle_endtag(self, name):
        while self.open and self.open[-1] != name and self.open[-1] in self.OPEN_ENDED and name in self.open:
            self.open.pop()
        if self.open and self.open[-1] == name:
            self.open.pop()
        elif name not in self.ALONE:
            self.wrong = self.wrong or f"line {self.getpos()[0]} of the page as built: </{name}> inside <{self.open[-1] if self.open else 'nothing'}>"


def nesting(site, pages, problems):
    for name in pages:
        t = Tags()
        t.feed((site / f"{name}.html").read_text(encoding="utf-8"))
        if t.wrong:
            problems.append(f"{name}.md: {t.wrong}")


def attributes(site, problems):
    """alt, title and aria-label hold plain words. No "<" at all: "less than" is written in words there."""
    for f in [*site.glob("*.html"), *site.glob("tag/*.html"), *site.glob("cite/*.html")]:
        text = f.read_text(encoding="utf-8")
        for name, said in re.findall(r'\s(alt|title|aria-label)="([^"]*)"', text):   # shown code has &quot; in these places
            if "<" in html.unescape(said):
                problems.append(f'{f.relative_to(site)}: "<" in {name}: {html.unescape(said)[:110]}')


@cache
def headings():
    """(log page, heading) -> line, for every entry of the test log. The same rule as in analysis/reconcile/count.py."""
    return {(f.stem, re.sub(r" *<span[^>]*></span>", "", l[4:]).strip()): n for f in sorted(LOGS.glob("test-log-*.md")) for n, l in enumerate(read(f).split("\n"), 1) if l.startswith("### ")}


@cache
def table():
    return list(csv.DictReader(io.StringIO(read(TABLE), newline=""), delimiter="\t"))


@cache
def counts():
    """What a page may ask for: {count:log}, {count:affected}, {count:...} with each decision in entries.tsv, and from the two lists on
    reconcile.md: {count:repeated}, the tests marked "run again" that have left the first list, and {count:waiting}, all that still stand in either. {count:findings-sound} and the like: the rows of that page of findings; {count:all-findings}: of all three. {count:questions}: the rows of all pages of the ledger; {count:ledger-sound}, {count:failed-attempts} and the like: of one page.
    {count:files-as-sound}: the videos and series in the table of audio-composites; {count:files-proven}: without those that its first paragraph names as very likely."""
    rows = Counter(r["decision"] for r in table())
    listed = lambda heading: sum(l.split(" | ")[0].count("[[test-log-") for l in read(LOGS / "reconcile.md").partition(f"\n## {heading}")[2].partition("\n## ")[0].split("\n") if l.startswith("| [["))
    again, reopened = listed("Run again <"), listed("Dead ends")
    found = {f.stem: sum(l.startswith("| ") and not l.startswith(("| Finding |", "| ---")) for l in read(f).split("\n")) for f in LOGS.glob("findings*.md")}
    ledger = {f.stem: sum(l.startswith("| ") and not l.startswith(("| Question |", "| Idea |", "| ---")) for l in read(f).split("\n")) for f in (*LOGS.glob("ledger*.md"), LOGS / "failed-attempts.md")}
    ledger["questions"] = sum(n for name, n in ledger.items() if name != "failed-attempts")
    pages, table_of = ROOT / "wiki/pages", lambda f, head: f.partition(head)[2].partition("\n\n")[0].split("\n")
    rows_of = lambda f, first: [int(x.strip(" *").replace(",", "")) for x in re.search(rf"^\| (?:\*\*)?{first}(?:\*\*)? \|(.*)\|$", f, re.M)[1].split("|")]
    channels, repeat, sounds = (read(pages / f) for f in ("start/channels.md", "start/repeat.md", "sound/audio-composites.md"))
    _, _, online, held, lost = rows_of(channels, "Accepted accounts")
    played = {x for l in table_of(sounds, "| Video | File or text |") if l.startswith("| [") or l.startswith("| The long") for x in re.findall(r"\[\[([\w-]+)", l.split(" | ")[0])} - {"third-channel", "ot-channel"}
    more = {"videos-online": online, "videos-held": held, "videos-lost": lost, "videos-first-channel": rows_of(channels, "First YouTube channel")[2], "videos-second-channel": rows_of(channels, "Second YouTube channel")[2], "files-as-sound": len(played), "files-proven": len(played) - len(re.split(", | and ", re.search(r"very likely in ([^.\[]+)", sounds)[1])),
            "repeat": sum(l.startswith("| [") for l in table_of(repeat, "| Result | Videos | Time |")), "repeat-more": sum(l.startswith("| [") for l in table_of(repeat, "| Result | Videos | Also needed |"))}
    return {**ledger, **more, "log": len(headings()), "affected": sum(rows.values()) - rows["unaffected"], "repeated": rows["run again"] - again, "waiting": again + reopened, **{d: rows[d] for d in DECISIONS}, **found, "all-findings": sum(found.values())}


def words(n):
    """A number below 100 in words."""
    few = ["no", "one", *NUMBERS]
    return few[n] if n <= 20 else ("twenty thirty forty fifty sixty seventy eighty ninety".split()[n // 10 - 2] + (f"-{few[n % 10]}" if n % 10 else ""))


def fill(text, name, problems):
    def number(m):
        if m[1] in counts():
            n, how = counts()[m[1]], m[2]
            return f"{round(n, -3):,}" if how == "thousands" else words(n) if how == "words" and n < 100 else words(n).capitalize() if how == "Words" and n < 100 else f"{n:,}"
        problems.append(f"{name}:{text.count(chr(10), 0, m.start()) + 1}: {m[0]} is unknown. There are: {', '.join(sorted(counts()))}")
        return m[0]
    return re.sub(r"\{count:([^{}|\n]*)(?:\|(words|Words|thousands))?\}", number, text)


def folds(text, name, problems):
    for m in re.finditer(r"<details[^>]*>\s*<summary>(.*?)</summary>(.*?)</details>", text, re.S):
        head, body = re.sub(r"<[^>]+>", "", m[1]), m[2]
        rows = len(re.findall(r"^\|", body, re.M)) - 2 * len(re.findall(r"^\| ?:?---", body, re.M))
        points = len(re.findall(r"^- ", body, re.M))
        for n, what in re.findall(rf"(?:^|: )(?:The |All )?(\d[\d,]*|{'|'.join(NUMBERS)}) ({COUNTED})\b", head, re.I):
            n = NUMBERS.get(n.lower()) or int(n.replace(",", ""))
            if (rows or points) and n not in (rows, points):
                problems.append(f'{name}:{text.count(chr(10), 0, m.start(1)) + 1}: the folded heading says {n} {what}, but it holds {f"{rows} rows" if rows else f"{points} points"}')


def log_table(problems):
    """Every log entry has one decision in entries.tsv; count.txt is fresh; the two pages that give the number of tests ask for it."""
    heads, rows = headings(), table()
    have = Counter((r["page"], r["entry"]) for r in rows)
    for (page, entry), n in heads.items():
        if have[page, entry] != 1:
            problems.append(f"{page}.md:{n}: {have[page, entry] or 'no'} rows in analysis/reconcile/entries.tsv for the entry: {entry[:70]}")
    for n, r in enumerate(rows, 2):
        if (r["page"], r["entry"]) not in heads:
            problems.append(f"analysis/reconcile/entries.tsv:{n}: not in the log: {r['page']}, {r['entry'][:70]}")
        if r["decision"] not in DECISIONS:
            problems.append(f"analysis/reconcile/entries.tsv:{n}: unknown decision {r['decision']!r}")
    now = subprocess.run([sys.executable, "-B", "analysis/reconcile/count.py"], cwd=ROOT, capture_output=True, text=True).stdout
    if not now.startswith(f"{len(heads)} entries in the log, {len(rows)} checked"):
        problems.append(f"analysis/reconcile/count.py counts otherwise than the build ({len(heads)} entries, {len(rows)} rows): {now[:60].strip()}")
    if now != (TABLE.parent / "count.txt").read_text(encoding="utf-8"):
        problems.append("analysis/reconcile/count.txt:1: outdated. Run python3 -B analysis/reconcile/count.py > analysis/reconcile/count.txt")
    for f in ("ledger.md", "reconcile.md"):
        for n, l in enumerate(read(LOGS / f).split("\n"), 1):
            for x in re.findall(r"check of \d+ tests|[Tt]he \d+ tests in the log|the \d+ entries|\| \*\*\d+\*\* \|", l):
                problems.append(f'{f}:{n}: "{x}" is written by hand. Write {{count:log}}, see STYLE.md')


def log_index(site, problems):
    """Compares the source of test-log.md with the built log pages, so that the addresses are the real ones."""
    clean = lambda s: html.unescape(re.sub(r"<[^>]+>", "", re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", s))).replace("\ufe0e", "").strip()
    lines = read(LOGS / "test-log.md").split("\n")
    names = {m[2]: m[1] for l in lines if (m := re.match(r"\| \[\[(test-log-[a-z-]+)\|([^\]]+)\]\]", l))}   # the table of the log pages at the top
    at, order, subjects = {}, [], {}   # (page, id) -> number of the entry; the entries; page -> its subjects
    for page in names.values():
        subject, source = "", [n for (p, _), n in headings().items() if p == page]
        for level, inside, words in re.findall(r"<h([23])( [^>]*)>(.*?)</h\1>", (site / f"{page}.html").read_text(encoding="utf-8").partition('<main')[2], re.S):
            ids = re.findall(r'\bid="([^"]+)"', inside + words)
            if level == "2" and ids:
                subject = clean(words)
                subjects.setdefault(page, []).append(subject)
            elif level == "3" and ids and source:
                at.update({(page, i): len(order) for i in ids})
                order.append((page, subject, source.pop(0), clean(words)))
    page = subject = None
    seen, last, listed = {}, -1, {}
    for n, l in enumerate(lines, 1):
        if l.startswith("## "):
            page, subject = names.get(clean(l[3:])), None
        elif l.startswith("### ") and page:
            subject = clean(l[4:])
            listed.setdefault(page, []).append(subject)
        elif page and l.startswith("| ") and not re.match(r"\| (Test \||:?---)", l):
            m = re.search(r"\[\[(test-log-[a-z-]+)#([^|\]]+)", l)
            k = at.get(m.groups()) if m else None
            if k is None:
                problems.append(f"test-log.md:{n}: this row leads to no entry of the log: {l[:80]}")
                continue
            where = order[k]
            if k in seen:
                problems.append(f"test-log.md:{n}: the same entry as in line {seen[k]}")
            elif where[0] != page or subject and where[1] != subject:
                problems.append(f"test-log.md:{n}: the entry stands in {where[0]}.md under \"{where[1]}\": {where[3][:70]}")
            else:
                if k < last:
                    problems.append(f"test-log.md:{n}: in {page}.md this entry comes before the one above it: {where[3][:70]}")
                last = k
            seen.setdefault(k, n)
    for k, (page, subject, n, words) in enumerate(order):
        if k not in seen:
            problems.append(f"{page}.md:{n}: not in the list of all tests, test-log.md: {words[:70]}")
    for page, given in listed.items():
        if given != [s for s in subjects.get(page, []) if s in given]:
            problems.append(f"test-log.md: the subjects of {page} stand in another order than on its page")


def signs(site, problems):
    """No page may show U+FE0E inside code or pre or in the name of a video file, or carry it in the address or name of a file. No program and no table of checks/ may hold it."""
    for f in sorted(site.rglob("*.html")):
        t = f.read_text(encoding="utf-8")
        if "\ufe0e" not in t:
            continue
        inside = [m[0] for m in re.finditer(r"<(code|pre)\b.*?</\1>", t, re.S) if "\ufe0e" in m[0]] + re.findall(r'(?:href|src|download)="[^"]*\ufe0e[^"]*"', t)
        shown = re.sub(r"<(script|style)\b.*?</\1>", "", t, flags=re.S)
        inside += re.findall(r"♐\ufe0e[^\s<>\"♐]*(?: [^\s<>\"♐]+){0,3}?\.(?:mp4|webm|mkv)\b", shown)   # a file name in ordinary text
        if inside:
            problems.append(f"{f.relative_to(site)}: U+FE0E after the sign in {len(inside)} commands, file names or addresses, which then fail when copied: {inside[0][:80]!r}")
    for f in sorted((ROOT / "checks").rglob("*")):
        if f.is_file() and f.suffix in (".py", ".tsv", ".txt", ".csv", ".md") and b"\xef\xb8\x8e" in f.read_bytes():
            problems.append(f"{f.relative_to(ROOT)}: holds U+FE0E, which no file name has")


def addresses(site, problems):
    """An address may hold parentheses, but only in pairs, as in https://en.wikipedia.org/wiki/Brill_(fish)."""
    for f in sorted(site.rglob("*.html")):
        for u in dict.fromkeys(re.findall(r'href="(https?://[^"]*)"', f.read_text(encoding="utf-8"))):
            if u.count(")") > u.count("(") or u[-1] in ",;]":
                problems.append(f"{f.relative_to(site)}: the link {u} ends with a sign that does not belong to the address")


def composite(problems):
    """Texts of pages only: a summary in the front matter stands alone in lists, and the log pages are records."""
    for f in sorted((ROOT / "wiki/pages").rglob("*.md")):
        if f.stem in MAY_EXPLAIN or f.stem.startswith("test-log"):
            continue
        text = read(f)
        start = text.find("\n---\n", 4) if text.startswith("---\n") else 0
        for n, l in enumerate(text[start:].split("\n"), text.count("\n", 0, start) + 1):
            said = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", l)
            if m := next(filter(None, (re.search(x, said, re.I) for x in EXPLAINED)), None):
                problems.append(f'{f.name}:{n}: explains a composite again: "{m[0]}". Link [[composites|composite]] instead, or name the page with a reason in MAY_EXPLAIN, wiki/checks.py')


GRADES = "unknown|possible|likely|very likely|proven".split("|")


def grade(words):
    """The first grade named in some words. Words without one state a fact, which counts as proven."""
    m = re.search(r"\b(very likely|likely|possibl[ey]|unknown|proven)\b", words, re.I)
    return GRADES.index(m[1].lower().replace("possibly", "possible")) if m else GRADES.index("proven")


def grades(problems):
    """wiki/grades.tsv has a line for each place that grades a result. The first line of a result is the page of the video, which decides.
    "words" is a pattern that must fit once in that file. The grade is read from its brackets ( ), or from all that it fits."""
    decides = {}
    for n, row in enumerate(csv.DictReader(io.StringIO(read(ROOT / "wiki/grades.tsv")), delimiter="\t", quoting=csv.QUOTE_NONE), 2):
        file = ROOT / row["file"] if "/" in row["file"] else next((ROOT / "wiki/pages").rglob(row["file"] + ".md"))
        found = list(re.finditer(row["words"], html.unescape(read(file))))
        if len(found) != 1:
            problems.append(f"grades.tsv:{n}: the words on {row['result']} fit {len(found)} times in {row['file']}, not once. Compare its grade with the page of the video, then correct the pattern")
            continue
        has = grade(found[0][1] if found[0].re.groups else found[0][0])
        first, page = decides.setdefault(row["result"], (has, row["file"]))
        if has != first:
            problems.append(f"{row['file']}: {row['result']} is graded {GRADES[has]}, {'higher' if has > first else 'lower'} than on {page}, which says {GRADES[first]}")


def private(cited, problems):
    """Returns a function that blots out the private words in a line, and a note on the files that no page cites."""
    try:
        words = [w for l in WORDS.read_text(encoding="utf-8").splitlines() if (w := l.strip()) and not w.startswith("#")]
    except OSError:
        words = []
    if not words:
        return str, "No list of private words is on this computer, so none were looked for"
    hide = lambda s: re.sub("|".join(map(re.escape, sorted(words, key=len, reverse=True))), "[private]", s, flags=re.I)
    # The words go in by standard input: not on the command line, not into a file. With -l and LC_ALL=C this takes 0.2 seconds; with line numbers it takes a minute.
    looked = subprocess.run(["git", "grep", "--untracked", "-z", "-l", "-I", "-i", "-F", "-f", "-", "--", "."], cwd=ROOT, input="\n".join(words).encode() + b"\n",
                           env={**os.environ, "LC_ALL": "C"}, stdout=subprocess.PIPE)
    if looked.returncode > 1:   # 1: nothing found
        problems.append(f"private words were not looked for: git grep ended with code {looked.returncode}")
    found = looked.stdout.decode("utf-8", "replace").split("\0")
    others = 0
    for f in filter(None, found):
        if not (f in cited or f.startswith("wiki/")):
            others += 1
            continue
        ns = [str(n) for n, l in enumerate((ROOT / f).read_text(encoding="utf-8", errors="replace").split("\n"), 1) if hide(l) != l]
        more = f", and in {len(ns) - 1:,} more lines: {', '.join(ns[1:8])}{' ...' if len(ns) > 8 else ''}" if ns[1:] else ""
        problems.append(f"{f.removeprefix('wiki/pages/')}:{ns[0] if ns else '?'}: a private word{more}")
    return hide, f"{others} project files that no page cites hold private words. They are in the list of all files" if others else ""
