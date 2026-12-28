#!/usr/bin/env python3
"""Lists passages in the wiki that may be written in a clipped style, for a person to judge.

    python3 tools/clipped.py                    the number of candidates on each page
    python3 tools/clipped.py start/words lock   every candidate on these pages, with its line
    python3 tools/clipped.py --all              every candidate on every page
    python3 tools/clipped.py --short 12 lock    counts sentences of up to 12 words as short, for a closer look

Four kinds are listed:
    label      a bold label of one word in front of a description ("**Watch.** The player ...")
    run        three or more sentences of eight words or fewer, one after another
    fragment   a sentence in which no verb was recognized (a rough test, by word lists)
    talk       a question, a contraction, an exclamation, "we", "you" or a conversational phrase

Skipped: the header fields, tables, quotations, code, blocks (::image and so on), HTML lines and
corrections. The list is a guide for reading and not a target. The rule is in wiki/STYLE.md,
"Complete sentences". Labels that work as terms, as in a glossary, are meant to stay.
"""
import re, sys
from pathlib import Path

PAGES = Path(__file__).resolve().parent.parent / "wiki/pages"
SHORT = 8
VERBS = set("""is are was were be been being am has have had do does did can could may might must shall
should will would became become begins begin began ends end ended stands stand stood lies lie lay holds hold held gives give gave
makes make made shows show takes take took says say said comes come came goes go went runs run ran keeps keep kept
finds find found reads read plays play sounds sound looks look looked fits fit agrees agree differs differ
remains remain starts start stops stop contains contain needs need uses use matches match repeats repeat
means mean follows follow lists list explains explain describes describe leaves leave left puts put sets set cuts cut
falls fall fell rises rise rose changes change changed appears appear covers cover carries carry helps help
returns return covers sits sit sat lasts last lasted counts count draws draw drew drawn writes write wrote written
knows know knew known sees see saw seen hears hear heard sends send sent brings bring brought gets get got
fails fail works work moves move turns turn proves prove tells tell told rests rest depends depend belongs belong
suggests suggest supports support predicts predict excludes exclude allows allow exists exist occurs occur
seems seem spells spell speaks speak spoke compares compare opens open saves save costs cost measures measure
states state names name produces produce creates create applies apply requires require consists consist
reaches reach passes pass prints print points point marks mark links link adds add gains gain loses lose lost
rules rule reports report records record calls call asks ask answers answer yields yield grows grow shares share
provides provide introduces reconstructs retrieves resembles resemble corresponds correspond results result
score scores gather gathers confirm confirms decide decides favor favors limit limits lack lacks avoid avoids convert
converts affect affects alternate alternates lead leads learn learns store stores amount amounts continue continues
prefer prefers form forms stray jump jumps range ranges sort sorts build builds built choose chooses chose select selects lay laid
lower lowers average averages behave behaves hang hangs hung press presses reduce reduces remove removes refuse refuses
assume assumes contradict contradicts resist act acts add share fix fixes rate rates pick picks type types happen happens
equals equal counts explain explains varies vary survives survive joins join crosses cross fills fill drops drop
wants want tries try includes include crops crop loads load replaces replace indicates indicate""".split())
TALK = re.compile(r"[?!](?=[\s\"”*)]|$)|\b\w+n['’]t\b|\b(?:it|that|there|here|what)['’]s\b|\b(?:we|our|us|you|your)\b"
                  r"|\b(?:of course|in fact|after all|by the way|at first glance|so far, so|the trick|turns out|"
                  r"nothing more|that is all|no luck|a lot of|kind of like|sort of|pretty much|guess what|so what)\b", re.I)
ABBR = re.compile(r"\b(?:e\.g|i\.e|etc|vs|No|Mr|Dr|St|approx|ca|Fig|U\.S|p|a\.m|p\.m)\.$")


def plain(t):
    """The words a reader sees."""
    t = re.sub(r"<[^>]+>", "", t)
    t = re.sub(r"\[\[([^\]|]*)\|([^\]]*)\]\]", r"\2", t)
    t = re.sub(r"\[\[([^\]]*)\]\]", r"\1", t)
    t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"`[^`]*`", "CODE", t)
    return t


def unquoted(t):
    return re.sub(r"“[^”]*”|\"[^\"]*\"", "QUOTE", t)


def blocks(path):
    """(line number, kind, text) of each paragraph, list item and heading of running prose."""
    lines = path.read_text().split("\n")
    n = 0
    if lines and lines[0] == "---":
        n = lines.index("---", 1) + 1
    out, cur, start, code, corr = [], [], 0, False, False

    def flush():
        nonlocal cur
        if cur:
            out.append((start, "text", " ".join(cur)))
        cur = []
    for i in range(n, len(lines)):
        s = lines[i].strip()
        if s.startswith(("```", "~~~")):
            flush(); code = not code; continue
        if code:
            continue
        if "<summary>Corrections to this page" in s:
            corr = True
        if "</details>" in s:
            corr = False
        if corr:
            continue
        if not s or s.startswith(("|", ">", "::", "<details", "</", "<div", "<summary")) or lines[i].startswith("    ") and not cur \
                and not re.match(r"[-*\d]", s):
            flush(); continue
        if s.startswith("#"):
            flush(); out.append((i + 1, "head", s.lstrip("# "))); continue
        if re.match(r"([-*]|\d+\.)\s", s):
            flush(); s = re.sub(r"^([-*]|\d+\.)\s+", "", s)
        if not cur:
            start = i + 1
        cur.append(s)
    flush()
    return out


def sentences(t):
    t = re.sub(r"\*\*", "", t)
    parts, buf = [], ""
    for p in re.split(r"(?<=[.!?])(?=\s)|(?<=[.!?][\"”*)])(?=\s)", t):
        buf += p
        if ABBR.search(buf.strip()):
            continue
        parts.append(buf.strip()); buf = ""
    if buf.strip():
        parts.append(buf.strip())
    return parts


def words(s):
    return re.findall(r"[\w'’⊕♐.,:%×-]*\w[\w'’%]*", s)


def verbless(s):
    w = [x.lower().strip(".,:") for x in words(s)]
    return len(w) > 0 and not any(x in VERBS or re.search(r"[a-z]{2}ed$", x) or x.endswith(("n't", "n’t")) for x in w)


def candidates(path):
    found = []
    for line, kind, raw in blocks(path):
        text = plain(raw)
        if kind == "head":
            if TALK.search(unquoted(text)):
                found.append((line, "talk", "## " + text))
            continue
        m = re.match(r"\*\*([^*\s]+)[.:]\*\*[.:]?\s+\S", text)
        if m:
            found.append((line, "label", text[:110]))
            text = text[text.index("**", 2) + 2:].strip()
        else:
            text = re.sub(r"^\*\*[^*]+[.:]\*\*[.:]?\s+", "", text)   # a longer label is a topic, not a sentence
        ss = [s for s in sentences(unquoted(text))]
        run = []
        for s in ss + [None]:
            if s is not None and len(words(s)) <= SHORT:
                run.append(s); continue
            if len(run) >= 3:
                found.append((line, "run", " ".join(run)))
            run = []
        for s in ss:
            if s.endswith((".", "!", "?")) and verbless(s):
                found.append((line, "fragment", s))
            if TALK.search(s):
                found.append((line, "talk", s))
    return found


def main(args):
    global SHORT
    if "--short" in args:
        i = args.index("--short")
        SHORT = int(args[i + 1])
        args = args[:i] + args[i + 2:]
    pages = sorted(PAGES.rglob("*.md"))
    named = [a for a in args if not a.startswith("-")]
    if named:
        pages = [p for p in pages if p.stem in named or str(p.relative_to(PAGES))[:-3] in named or p.parent.name + "/" in named]
    if named or "--all" in args:
        for p in pages:
            for line, kind, text in candidates(p):
                print(f"{p.relative_to(PAGES)}:{line}\t{kind}\t{text}")
        return
    total = {}
    print("label  run  fragment  talk  page")
    for p in pages:
        c = [k for _, k, _ in candidates(p)]
        n = [c.count(k) for k in ("label", "run", "fragment", "talk")]
        for k, v in zip(("label", "run", "fragment", "talk"), n):
            total[k] = total.get(k, 0) + v
        if sum(n):
            print("%5d%5d%10d%6d  %s" % (*n, p.relative_to(PAGES)))
    print("%5d%5d%10d%6d  all pages" % tuple(total.values()))


if __name__ == "__main__":
    main(sys.argv[1:])
