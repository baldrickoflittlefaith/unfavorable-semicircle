"""Collects statements that are made in more than one place of the wiki, with their numbers and their degrees of
certainty, and lists pairs that may contradict each other. Every hit has to be judged by reading.

    python3 -B analysis/consistency/collect.py          from the project folder; writes to analysis/consistency/out/ (not kept)

near.txt      two numbers of three digits or more that differ by at most 0.3%, in statements on the same subject
alike.txt     statements with nearly the same words but other numbers
degrees.txt   each row of the findings and of the families, with the rows of the video's page that resemble it most
"""

import collections
import csv
import glob
import math
import os
import re

OUT = "analysis/consistency/out"
STOP = set("the a an of in is are and to it that by for with as at on from was were be its this which not or one two has have had their than no only same all but each into about they he where when also so".split())
DEGREE = re.compile(r"\b(proven|very likely|likely|possible|unknown|refuted|excluded|not settled|open)\b", re.I)
NUMBER = re.compile(r"(?<![\w.,/#-])\d{1,3}(?:,\d{3})+(?:\.\d+)?(?![\w])|(?<![\w.,/#-])\d+(?:\.\d+)?(?![\w])")


def plain(text):
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\[@[^\]]*\]", "", text)
    text = re.sub(r"\[\[([^\]|]*)\|([^\]]*)\]\]", r"\2", text)
    text = re.sub(r"\[\[([^\]]*)\]\]", r"\1", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[*`]", "", text)
    return re.sub(r"\s+", " ", text).strip()


def subject_names():
    names = {}
    for path in glob.glob("wiki/pages/**/*.md", recursive=True):
        title = re.search(r"^title: (.*)$", open(path).read(), re.M)
        if title and re.fullmatch(r"[⊕♐]?[A-Z0-9][A-Z0-9 -]{2,}", title[1].strip().strip('"')):
            names[title[1].strip().strip('"⊕♐')] = path
    return names


def statements():
    """Yields place, text, subjects. A place is file:line."""
    names = subject_names()
    by_path = {v: k for k, v in names.items()}
    finder = re.compile(r"\b(" + "|".join(sorted(map(re.escape, names), key=len, reverse=True)) + r")\b")
    result = []
    for path in sorted(glob.glob("wiki/pages/**/*.md", recursive=True)):
        head = 0
        entry = ""
        for number, line in enumerate(open(path), 1):
            if line.strip() == "---" and head < 2:
                head += 1
                continue
            if head < 2 and not line.startswith(("summary:", "length:", "count:", "held:", "shows:")):
                continue
            if line.startswith("#"):
                entry = plain(line)
            if line.startswith(("::cloud", "```", "[[", "::sound", "::video")) or not line.strip():
                continue
            text = plain(line)
            pieces = [text] if line.startswith("|") else re.split(r"(?<=[.!?])\s+(?=[A-Z0-9⊕♐])", text)
            context = set(finder.findall(entry))
            for piece in pieces:
                subjects = set(finder.findall(piece)) or context or ({by_path[path]} if path in by_path else set())
                if path in by_path:
                    subjects = subjects | {by_path[path]}
                result.append((f"{path[11:]}:{number}", piece, subjects))
    for path in sorted(glob.glob("checks/*/checks.tsv")):
        folder = path.split("/")[1]
        for number, row in enumerate(csv.DictReader(open(path), delimiter="\t", quoting=csv.QUOTE_NONE), 2):
            text = plain(f"{row['shows']}. {row['expected']}. Control: {row['control']}")
            page = {k for k, v in names.items() if v.endswith(f"/{folder}.md")}
            result.append((f"{path}:{number}", text, set(finder.findall(text)) | page))
    return result


def words(text):
    return {w for w in re.findall(r"[a-zà-ÿ]{3,}|[A-Z][A-Z0-9]{2,}", text) if w not in STOP}


def spots_of(text):
    """Each number with the word after it and the words within about 45 characters."""
    return [(m[0], next(iter(re.findall(r"[a-zà-ÿ]{2,}|%|×", text[m.end() : m.end() + 14])), ""), words(text[max(0, m.start() - 45) : m.end() + 45])) for m in NUMBER.finditer(text)]


def same_thing(a, b, n, n2):
    """The strongest overlap of the surroundings of number n in statement a and of n2 in b."""
    best = 0
    for x, unit, around in spots_of(a):
        for y, unit2, around2 in spots_of(b):
            if x == n and y == n2:
                best = max(best, len(around & around2) + (1.5 if unit and unit == unit2 else 0))
    return best


def neighbours(a, b):
    """Two rows of one table or lines of one listing are different things."""
    (x, m), (y, n) = a[0].split(":"), b[0].split(":")
    return x == y and (abs(int(m) - int(n)) < 25 or a[1][:1] == b[1][:1] == "|" or x.startswith(("start/repeat", "research/coverage")))


def value(n):
    return float(n.replace(",", ""))


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = [(p, t, s, words(t), set(NUMBER.findall(t))) for p, t, s in statements()]
    count = collections.Counter(w for r in rows for w in r[3])
    weight = {w: math.log(len(rows) / c) for w, c in count.items()}
    numbered = [r for r in rows if r[4]]
    print(f"{len(rows):,} statements, {len(numbered):,} with numbers")

    def alike(a, b):
        common = sum(weight[w] ** 2 for w in a[3] & b[3])
        return common / math.sqrt(sum(weight[w] ** 2 for w in a[3]) * sum(weight[w] ** 2 for w in b[3]) or 1)

    # near numbers
    spots = sorted((value(n), n, i) for i, r in enumerate(numbered) for n in r[4] if len(re.sub(r"\D", "", n).lstrip("0")) >= 3 and not re.fullmatch(r"20[12]\d", n))
    hits = {}
    compared = 0
    for k, (v, n, i) in enumerate(spots):
        for v2, n2, j in spots[k + 1 :]:
            if v2 > v * 1.003 + 1e-9:
                break
            if v2 == v or i == j:
                continue
            a, b = numbered[i], numbered[j]
            if not a[2] & b[2] or neighbours(a, b):
                continue
            compared += 1
            if n in b[4] or n2 in a[4] or ("." in n) != ("." in n2) and value(n) > 100 and (round(v2) == v or round(v) == v2):
                continue
            score = alike(a, b)
            if score > 0.12 and same_thing(a[1], b[1], n, n2) >= 3:
                hits[(min(i, j), max(i, j), n, n2)] = score
    with open(f"{OUT}/near.txt", "w") as file:
        for (i, j, n, n2), score in sorted(hits.items(), key=lambda x: -x[1]):
            print(f"## {score:.2f}  {n} / {n2}\n  {numbered[i][0]}: {numbered[i][1][:420]}\n  {numbered[j][0]}: {numbered[j][1][:420]}", file=file)
    print(f"near: {compared:,} pairs of numbers, {len(hits):,} listed")

    # alike statements
    index = collections.defaultdict(list)
    for i, r in enumerate(numbered):
        for w in r[3]:
            if count[w] <= 400:
                index[w].append(i)
    listed, compared = [], 0
    for i, a in enumerate(numbered):
        near = collections.Counter(j for w in a[3] if count[w] <= 400 for j in index[w] if j > i)
        for j, shared in near.items():
            b = numbered[j]
            if shared < 3 or a[4] == b[4] or a[4] <= b[4] or b[4] <= a[4]:
                continue
            if a[0].split(":")[0] == b[0].split(":")[0] and a[0].split(":")[0].startswith("research/test-log"):
                continue
            if a[2] and b[2] and not a[2] & b[2] or neighbours(a, b):
                continue
            compared += 1
            score = alike(a, b)
            if score < 0.25:
                continue
            best = max((same_thing(a[1], b[1], n, n2), n, n2) for n in a[4] - b[4] for n2 in b[4] - a[4])
            if best[0] >= 3.5:
                listed.append((score * best[0], i, j, best))
    with open(f"{OUT}/alike.txt", "w") as file:
        for score, i, j, best in sorted(listed, reverse=True):
            a, b = numbered[i], numbered[j]
            print(f"## {score:.1f}  {best[1]} / {best[2]}\n  {a[0]}: {a[1][:600]}\n  {b[0]}: {b[1][:600]}", file=file)
    print(f"alike: {compared:,} pairs of statements, {len(listed):,} listed")

    # degrees
    graded = [r for r in rows if DEGREE.search(r[1])]
    differ = []
    stems = {k: os.path.basename(v)[:-3] for k, v in subject_names().items()}
    tried = 0
    for i, a in enumerate(graded):
        for b in graded[i + 1 :]:
            x, y = a[0].split(":")[0], b[0].split(":")[0]
            if x == y or not a[2] & b[2] or "test-log" in x or "test-log" in y:
                continue
            tried += 1
            one, two = ({m.lower() for m in DEGREE.findall(re.sub(r"very likely", "very_likely", r[1]).replace("very_likely", "very likely"))} for r in (a, b))
            if one == two:
                continue
            score = alike(a, b)
            if score > 0.34:
                differ.append((score, a, b, one, two))
    with open(f"{OUT}/degrees-differ.txt", "w") as file:
        for score, a, b, one, two in sorted(differ, key=lambda x: -x[0]):
            print(f"## {score:.2f} {'+'.join(sorted(one))} / {'+'.join(sorted(two))}\n  {a[0]}: {a[1][:400]}\n  {b[0]}: {b[1][:400]}", file=file)
    print(f"degrees that differ: {tried:,} pairs, {len(differ)} listed")
    first = [r for r in graded if re.match(r"(research/findings|families/)", r[0])]
    compared = shown = 0
    with open(f"{OUT}/degrees.txt", "w") as file:
        for a in first:
            best = sorted(((alike(a, b), b) for b in graded if a[2] & b[2] and b[0].split(":")[0] != a[0].split(":")[0]), key=lambda x: -x[0])
            compared += len(best)
            best = [x for x in best[:4] if x[0] > 0.2]
            if best:
                shown += 1
                print(f"## {a[0]}: {a[1][:700]}", file=file)
                for score, b in best:
                    print(f"    {score:.2f} {b[0]}: {b[1][:450]}", file=file)
    print(f"degrees: {len(first)} graded rows, {compared:,} pairs, {shown} listed")


def fits(n, others):
    """True if number n is one of the others, or one is the other rounded."""
    v, d = value(n), len(n.split(".")[1]) if "." in n else 0
    for m in others:
        w, e = value(m), len(m.split(".")[1]) if "." in m else 0
        if abs(v - w) <= (0.5 * 10 ** -min(d, e) + 1e-9 if d != e else 0):
            return True
        if d == e == 0 and w > 1000 and v % 10 == 0 and abs(v - w) < 0.006 * w:
            return True
    return False


def missing():
    """missing.txt: statements about one video that stand elsewhere than on its page, with the numbers that its page and
    the pages of its sound do not have. The test log is left out here."""
    names = subject_names()
    rows = statements()
    own = collections.defaultdict(set)
    for name, path in names.items():
        stem = os.path.basename(path)[:-3]
        for near in glob.glob(f"wiki/pages/**/{stem}*.md", recursive=True):
            for m in NUMBER.findall(plain(open(near).read())):
                own[name].add(m)
    checked = listed = 0
    with open(f"{OUT}/missing.txt", "w") as file:
        for place, text, subjects in rows:
            if place.startswith(("research/test-log", "start/repeat")) or len(subjects) != 1:
                continue
            name = next(iter(subjects))
            if os.path.basename(names[name])[:-3] == os.path.basename(place.split(":")[0])[:-3]:
                continue
            found = [n for n in NUMBER.findall(text) if len(re.sub(r"\D", "", n)) > 1 and not re.fullmatch(r"201[5-9]|202\d", n)]
            checked += len(found)
            gone = [n for n in found if not fits(n, own[name])]
            if gone:
                listed += len(gone)
                print(f"{name}\t{place}\t{' '.join(gone)}\t{text}", file=file)
    print(f"missing: {checked:,} numbers looked up on the page of their video, {listed:,} not there")


main()
missing()
