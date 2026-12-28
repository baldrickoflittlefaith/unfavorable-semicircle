"""Test 4 of CHECKS.txt: unusual characters in the titles, and words in the first letters of the word titles.   usage: python3 -B titles.py > titles.txt"""
import collections, csv, glob, os, random, re, unicodedata as U
H = os.path.dirname(os.path.abspath(__file__)); R = H + "/../../"; T = collections.Counter(); where = collections.defaultdict(set)
def add(s, w): T[s] += 1; [where[c].add(w) for c in s]
for r in csv.DictReader(open(R + "analysis/videos.csv", encoding="utf-8")): add(r["title"], "videos.csv")
for f in glob.glob(R + "transcripts/twitter/*.csv") + glob.glob(R + "transcripts/brill*.csv"):
    for r in csv.DictReader(open(f, encoding="utf-8")): add(re.sub(r"\.mp4$", "", r.get("title") or r.get("file") or ""), os.path.basename(f))
for d in ("one-offs", "stabilitory-newing-BELT", "stabilitory-newing-BROTHER", "brine", "archive-org"):
    for p, _, fs in os.walk(R + d):
        for f in fs:
            if f.endswith((".mp4", ".webm", ".mkv")): add(re.sub(r"(-[\w-]{11})?\.(mp4|webm|mkv)$", "", f), d)
n = sum(T.values()); print(n, "titles read,", len(T), "different"); C = collections.Counter()
for s, k in T.items():
    for c in s: C[c] += k
print("characters other than A to Z, a to z, 0 to 9 and the plain space, with their Unicode names:")
for c, k in C.most_common():
    if not re.match(r"[A-Za-z0-9 ]", c): print(f"  U+{ord(c):04X} {U.name(c, 'no name')} ({U.category(c)}): {k} times, in", *sorted(where[c])[:4])
bad = [c for c in C if U.category(c) in ("Cf", "Cc", "Mn", "Zs", "Zl", "Zp", "Co", "Cn") and c != " "]; print("invisible or combining characters:", [f"U+{ord(c):04X} {U.name(c, '?')}: {C[c]}" for c in bad] or "none"); print("titles with two spaces in a row, or a space at an end:", sum(k for s, k in T.items() if "  " in s or s != s.strip()), [s for s in T if "  " in s or s != s.strip()])
W = set()
for p in glob.glob(R + "analysis/hunt/kept/dictionary/hunspell/en_US.dic"): W |= {w for l in open(p, encoding="utf-8", errors="replace") if re.fullmatch("[a-z]{4,12}", w := l.split("/")[0].strip())}
if not W: W = {w for f in glob.glob(R + "wiki/pages/**/*.md", recursive=True) for w in re.findall(r"\b[a-z]{4,12}\b", open(f, encoding="utf-8").read())}; print("no word list on this computer: the words of this wiki serve")
print("words of 4 to 12 letters:", len(W))
def cover(s):                                                               # most letters covered by words that do not overlap
    b = [0] * (len(s) + 1)
    for i in range(1, len(s) + 1): b[i] = max([b[i - 1]] + [b[i - k] + k for k in range(4, min(12, i) + 1) if s[i - k:i] in W])
    return b[-1]
rows = [r for r in csv.DictReader(open(R + "analysis/names-page/titles.tsv"), delimiter="\t")]; random.seed(4)
def test(name, s):
    v = cover(s); o = []
    for _ in range(2000): x = list(s); random.shuffle(x); o.append(cover("".join(x)))
    e = sum(z >= v for z in o); print(f"{name}: {v} of {len(s)} letters covered; random orders on average {sum(o) / 2000:.1f}, highest {max(o)}; as good or better {e} of 2,000"); return e
print("first letters, in order of the first video:"); s = "".join(r["words"][0].lower() for r in sorted(rows, key=lambda r: r["first"])); print("  " + s); test("  forwards", s); test("  backwards", s[::-1]); a2 = "".join(r["words"][-1].lower() for r in sorted(rows, key=lambda r: r["first"])); test("  last letters", a2)
S = [re.sub("[^a-z]", "", x.lower())[:len(s)] for x in ("the video you are looking for was never posted to this channel at all", "nobody will ever read the letters that begin these titles in order", "look behind the picture and find the second number written there twice", "there is always more to find when every name is placed in a single row", "come back when the harvest is over and count the stars above the field", "every sound that you have heard was once a file on some other machine", "please help me find the missing half of this picture before winter comes", "this message was hidden inside the titles for more than ten long years", "count the videos from first until last and write down each letter once", "only those people who wait until the last letter will understand this")]
print("planted:", sum(test("  sentence", x) <= 2 for x in S), "of 10 found")
