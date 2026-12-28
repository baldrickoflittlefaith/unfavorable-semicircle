"""Checks 1, 2 and 3 of CHECKS.txt: the words, the numbers and the order of the list.
Run from the project folder: nice python3 -I analysis/google-plus-page/strings.py"""
import re, os, base64, random, datetime, itertools, collections
WORDS = {"RETSPLIT": "2016-09-22", "STATICINDEF": "2019-03-28", "MAX_TENDMALFORM": "2016-09-22", "HOMESICKDELOCK": "2019-03-28"}
flat = lambda s: re.sub(r"[\s_\-]", "", s).upper()
titles = {flat(l.split("\t")[0]) for l in open("analysis/names-page/titles.tsv").read().splitlines()[1:]} | {"DELOCK", "RELOCK", "REDLOC", "RESQEN", "MAXTEND"}
songs = {flat(x) for x in ("Homesick", "Carolina in the Morning", "Bailey's Lucky Seven", "Away Down East in Maine", "Fairy Tail", "Voyager", "Golden Record")}

print("1a. WHOLE STRING IN SAVED MATERIAL (lines that quote the post itself are left out)")
quote = re.compile(r"MAX.?.?TEND.?.?MALFORM.{0,12}RETSPLIT|HOMESICK.?DELOCK|STATIC.?INDEF.?.?HOMESICK|RETSPLIT.{0,3}&", re.I)
hits = collections.defaultdict(collections.Counter); files = size = 0
for root in ("sources", "transcripts"):
    for d, _, fs in os.walk(root):
        for f in fs:
            if not f.endswith((".md", ".html", ".json", ".txt", ".tsv", ".csv", ".xml")): continue
            t = open(os.path.join(d, f), encoding="utf-8", errors="replace").read(); files += 1; size += len(t)
            for w in WORDS:
                rx = re.compile(r"[\s_\\-]{0,3}".join(flat(w)), re.I)
                for m in rx.finditer(t):
                    near = t[max(0, m.start() - 90):m.end() + 90]
                    hits[w]["the post quoted" if (w != "MAX_TENDMALFORM" and re.search(r"MALFORM|HOMESICK|RETSPLIT&|G\+|Google", near)) or (w == "MAX_TENDMALFORM" and "RETSPLIT" in near) else os.path.join(d, f)] += 1
print(f"   {files} files, {size/1e6:.0f} million characters")
for w in WORDS:
    other = [k for k in hits[w] if k != "the post quoted"]
    print(f"   {w}: {sum(hits[w].values())} places, {hits[w]['the post quoted']} quote the post, others in {len(other)} files", other[:4])

print("\n1b. TWO PARTS, EACH A TITLE OR A NAMED SONG;", len(titles), "titles,", len(songs), "names")
def halves(s, known): return [(s[:i], s[i:]) for i in range(2, len(s) - 1) if s[:i] in known and s[i:] in known]
def one(s, known): return [(s[:i], s[i:]) for i in range(2, len(s) - 1) if s[:i] in known or s[i:] in known]
for w in WORDS: print(f"   {w}: both parts", halves(flat(w), titles | songs), "| one part", one(flat(w), titles | songs))
print("   titles that contain or are contained in the two unexplained strings:", [(t, w) for w in ("RETSPLIT", "STATICINDEF") for t in titles if len(t) > 2 and (t in w or w in t)])

english = {l.strip().upper() for l in open("analysis/ramps/data/english-words.txt") if len(l.strip()) >= 4}
def words(s): return ([s] if s in english else []) + [(s[:i], s[i:]) for i in range(4, len(s) - 3) if s[:i] in english and s[i:] in english]
print("\n1c. FIXED CODES;", len(english), "English words of four letters or more")
shift = lambda s, k: "".join(chr((ord(c) - 65 + k) % 26 + 65) for c in s)
rng = random.Random(1)
for w in ("RETSPLIT", "STATICINDEF"):
    f = flat(w); forms = [(f"shift {k}", shift(f, k)) for k in range(1, 26)]; forms += [("backwards", f[::-1])] + [(f"backwards, shift {k}", shift(f[::-1], k)) for k in range(1, 26)]
    luck = sum(any(words(x) for x in [shift(r, k) for k in range(26)] + [shift(r[::-1], k) for k in range(26)]) for r in ("".join(rng.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ", k=len(f))) for _ in range(2000)))
    raw = base64.b64decode(f + "=" * (-len(f) % 4)) if len(f) % 4 != 1 else b""
    print(f"   {w}: as it stands {words(f)}; codes that give words {[(n, words(x)) for n, x in forms if words(x)]}; random strings that give words {luck} of 2000; Base64 {raw!r}")
print("   ordinary words at the start or end:", {w: [(w[:i], w[i:]) for i in range(3, len(w) - 1) if w[:i] in english or w[i:] in english] for w in ("RETSPLIT", "STATICINDEF")})

print("\n2. THE NUMBERS: the same way of writing for both")
first = {"⊕": ("2016-09-03", "Stabilitory Newing, first video"), "♐": ("2016-09-23", "second channel, first videos after ten weeks")}
def ymd(r):
    for c in range(1, len(r)): yield r[:c], r[c:]
def ok(m, d):
    try: return str(datetime.date(2016, m, d))
    except ValueError: return None
for name, f in (("year, month, day", lambda r: [ok(int(a), int(b)) for a, b in ymd(r)]), ("year, day, month", lambda r: [ok(int(b), int(a)) for a, b in ymd(r)]),
                ("year, day of the year", lambda r: [str(datetime.date(2016, 1, 1) + datetime.timedelta(int(r) - 1))])):
    v = [[x for x in f(r) if x] for r in ("39", "239")]
    print(f"   {name}: ⊕ {v[0] or 'no date'}, ♐ {v[1] or 'no date'} -> both start a run of videos: {first['⊕'][0] in v[0] and first['♐'][0] in v[1]}")

print("\n3. THE ORDER OF THE LIST")
LIST = "OR TW NE ST OT GO LA".split()
orders = {
 "made or first seen": dict(OR="2015-03-30", TW="2016-03-08T03:32", NE="2016-02-26T01:46", ST="2016-08-24", OT="2016-02-25T20", GO="2016-02-19", LA="2019-03-27"),
 "first named on Reddit or Discord": dict(OR="2015-06", GO="2016-02-25T21:53", OT="2016-02-26T07:07", TW="2016-03-14T18:45", NE="2016-03-14T20:28", ST="2016-09", LA="2019-03-28"),
 "alphabet, by code": {c: c for c in LIST},
 "alphabet, by address": dict(OR="UCL Z", TW="@unfavorablesemi", NE="UCLE", ST="UCEU", OT="UCA2", GO="1005", LA="@unfavorablesem"),
 "number of videos, falling": dict(OR=-88282, TW=-93389, NE=-321, ST=-82),
 "closing (thought of afterwards)": dict(OR="2016-02-25", TW="2017-09-15", NE="2017-09-15", ST="2017-09-15", GO="2019-04-02", LA="open")}
for n, k in orders.items():
    pairs = [(a, b) for a, b in itertools.combinations(LIST, 2) if a in k and b in k and k[a] != k[b]]; good = [p for p in pairs if k[p[0]] < k[p[1]]]
    print(f"   {n}: {len(k)} items, {len(good)} of {len(pairs)} pairs agree; against: {[a + ' before ' + b for a, b in pairs if (a, b) not in good]}")
c = orders["closing (thought of afterwards)"]
n = sum(all(c[a] <= c[b] for a, b in itertools.combinations([x for x in p if x in c], 2)) for p in itertools.permutations(LIST))
print(f"   orders of the seven that fit the closing dates: {n} of 5040")
