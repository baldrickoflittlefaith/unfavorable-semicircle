#!/usr/bin/env python3
"""Turns the British spelling, dates and usage of the wiki and its tools into American ones.

    python3 -B tools/american.py --check                     what would change, by kind and by file. Writes nothing
    python3 -B tools/american.py --check FILE ... --lines    the same for some files, with every changed line
    python3 -B tools/american.py --apply                     changes all files. It stops first, and names them, if any has
                                                             changes that are not committed; --force goes on all the same
    python3 -B tools/american.py --apply FILE ...            changes these files only
    python3 -B tools/american.py --report FOLDER             writes the lists for a person to read into FOLDER
    --root FOLDER                                            another copy of the project, for a trial

A second run changes nothing. Afterward build the wiki (python3 -B wiki/build.py).

What it changes: spelling (WORDS), dates ("5 May 2016" to "May 5, 2016", with a comma after the year inside a sentence), usage
(PHRASES), single quotation marks in page headers, and the exact places in programs that write a date or read a heading (EXACT).
In programs only the texts that people see are changed: text strings, and the help of Python programs. Names, keys and comments stay.

What it leaves alone: `code` and blocks of code, addresses, file names, link targets, blockquotes and words in double quotation marks
on pages (OWN names the exceptions), the titles in KEEP, programs whose SHA-256 a citation gives, and everything outside the list in files().

A heading or folded block whose words change gets its old address in a span, so that no link breaks; links stay on the old address.
The program works out every address with the markdown library, before and after. Fields "log:" in wiki/cites/ and the
table analysis/reconcile/entries.tsv have to name the present heading, so they follow it.
"""
import argparse, difflib, hashlib, html, io, json, os, re, subprocess, sys, tokenize
from collections import Counter, defaultdict
from functools import cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MONTH = "January|February|March|April|May|June|July|August|September|October|November|December"
SHORT = "Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sept?|Oct|Nov|Dec"

# ---- words ----------------------------------------------------------------
IZE = ("recogn normal styl summar synchron synthes organ reorgan real emphas minim maxim optim categor character util visual random special general "
       "standard final initial serial token memor modern neutral digit local material apolog critic harmon polar priorit quant symbol equal "
       "custom capital civil central crystall familiar formal hypothes ideal item jeopard legal magnet mechan mobil monopol patron penal personal "
       "popular pressur public rational scrutin stabil steril subsid sympath systemat theor vandal vapor vocal anonym binar discret factor "
       "linear parameter pixel raster vector colon author").split()
WORDS = [   # (pattern of the whole word in small letters, what takes its place). The first that fits is used
    (r"((?:re|un|dis|multi|off)?col|neighb|(?:un|dis)?fav|(?:mis)?behavi|(?:dis)?hon|hum|lab|rum|flav|harb|od|vap|sav|endeav|vig|splend|parl|cand|ferv|clam)our(|s|ed|ing|ings|ful|fully|less|able|ably|ite|ites|ism|hood|hoods|er|ers|ist|ists|al|ally)", r"\1or\2"),
    (r"gr[e]y(|s|ed|er|est|ing|ish|ness|scale)", r"gray\1"),
    (r"(epi)?centre(|s)", r"\1center\2"), (r"centred", "centered"), (r"centring", "centering"),
    (r"(centi|milli|kilo|nano|micro)?metre(s?)", r"\1meter\2"), (r"(milli|centi)?litre(s?)", r"\1liter\2"),
    (r"(theat|fib|calib|lust|somb|meag|sab|spect|och)re(s?)", r"\1er\2"),
    (r"catalogue(|s|d)", r"catalog\1"), (r"cataloguing", "cataloging"), (r"cataloged", "cataloged"), (r"analogue(s?)", r"analog\1"),
    (r"(un|re|over|psycho|cryptan)?analyse(d|r|rs|)", r"\1analyze\2"), (r"analysing", "analyzing"),
    (r"(un|re|de|dis|over)?(" + "|".join(IZE) + r")is(e|es|ed|er|ers|ing|ation|ations|able|ably)", r"\1\2iz\3"),
    (r"(un|re|mis|dis)?(label|model|travel|cancel|level|signal|channel|total|equal|tunnel|marvel|fuel|dial|spiral|pencil|funnel|shovel|bevel|chisel|quarrel|initial|rival|panel|counsel|jewel|swivel|unravel|parcel)l(ed|ing|ings|er|ers)", r"\1\2\3"),
    (r"(ful|dist|inst|enr|enthr)(i|o)l(|s|ment|ments)", r"\1\2ll\3"),
    (r"skilful(ly)?", r"skillful\1"), (r"wilful(ly)?", r"willful\1"),
    (r"(mis)?judgement(s?)", r"\1judgment\2"), (r"acknowledgement(s?)", r"acknowledgment\1"), (r"artefact(s?)", r"artifact\1"),
    (r"programme(s?)", r"program\1"), (r"licence(|s|d)", r"license\1"), (r"(def|off|pret)ence(s?)", r"\1ense\2"),
    (r"practis(e|es|ed|ing)", lambda m: "practic" + m[1]), (r"chequer(|s|ed)", r"checker\1"),
    (r"(mis|un)?learnt", r"\1learned"), (r"(mis)?spelt", r"\1spelled"), (r"dreamt", "dreamed"), (r"leant", "leaned"), (r"leapt", "leaped"), (r"spoilt", "spoiled"),
    (r"(to|back|for|after|up|down|in|out|on|north|south|east|west|sky|home)wards", r"\1ward"),
    (r"nought", "zero"), (r"noughts", "zeros"), (r"whilst", "while"), (r"amongst", "among"), (r"mould(|s|ed|ing|y)", r"mold\1"), (r"plough(|s|ed|ing)", r"plow\1"),
    (r"sceptic(|s|al|ism|ally)", r"skeptic\1"), (r"tyre(s?)", r"tire\1"), (r"ageing", "aging"), (r"cosy", "cozy"), (r"manoeuvre(|s|d)", r"maneuver\1"), (r"aluminium", "aluminum"),
    (r"orientated", "oriented"), (r"disorientated", "disoriented"), (r"maths", "math"), (r"anticlockwise", "counterclockwise"), (r"grey-green", "gray-green"),
    (r"focuss(ed|es|ing)", r"focus\1"), (r"travell?er(s?)", r"traveler\1"), (r"speciality", "specialty"), (r"tranquillity", "tranquility"), (r"ax(?:e)d", "axed"),
]
WORDS = [(re.compile(p), r) for p, r in WORDS]

# Usage. (kind, pattern, what takes its place). The list grew out of the pages: --report shows the wider candidates for reading
PHRASES = [
    ("full stop to period", r"\b([Ff])ull stop(s?)\b", lambda m: ("P" if m[1] == "F" else "p") + "eriod" + m[2]),
    ("per cent", r"\bper cent\b", "percent"),
    ("round to around", r"\b([Tt]urn(?:s|ed|ing)?|wrapp?(?:s|ed)|slid|comes|goes|spun|other way|wrong way|same way|right way|way|ways|walk|country) round\b(?!-)", r"\1 around"),
    ("round to around", r"(?<=[a-z*)] )(?<!\bto )(?<!\band )(?<!\bis )(?<!\bare )(?<!\bone )(?<!\beach )(?<!\bthe )(?<!\ba )(?<!\bper )round (?=(?:the|a|an|its|which|every|each)\b(?! (?:results?|numbers?|figures?|values?|colou?rs)\b))", "around "),
    ("round to around", r"(?<=[a-z0-9] )(?<!\bto )(?<!\band )(?<!numpy )round (?=(?:La Grande|(?:it|them)\b(?! differently)|that date|[A-Z]+(?: [A-Z])?'s ))", "around "),
    ("ticked to checked", r"\b(un)?ticked\b", r"\1checked"),
    ("autumn to fall", r"\bautumn (?=(?:of )?20\d\d)", "fall "),
    ("brackets to parentheses", r"\b([Ii]n|with|and) brackets\b", r"\1 parentheses"),
    ("brackets to parentheses", r"\b([Bb])rackets(?= \(0\.\d)", lambda m: ("P" if m[1] == "B" else "p") + "arentheses"),
    ("brackets to parentheses", r"\bbrackets(?=, footnote| reach)", "parentheses"),
    ("usage", r"\bany more(?=[;.,])", "anymore"), ("usage", r"\bdifferent to\b", "different from"), ("usage", r"\bat the weekend\b", "on the weekend"), ("usage", r"\bat weekends\b", "on weekends"),
    ("usage", r"\bin hospital\b", "in the hospital"), ("usage", r"\b([Hh])(ave|as|ad) got\b(?= (?:a|an|the|no|one|two|three|\d))", r"\1\2"),
]
PHRASES = [(k, re.compile(p), r) for k, p, r in PHRASES]

# Never changed, whatever stands in them: titles and names
KEEP = ["Colour Out of Space", "Grey's", "Unfavourable Semicircles", "unfavourable-semicircles", "Bureau of Labour", "Harbour Grace", "Labour Party"]
# Words in double quotation marks on pages that are this project's own, or the name of a button, and so follow the change
OWN = {"17 or 18 March", "until 15 September 2017", "with its colours changed", "ROOT is LOCUS 12 recoloured", "DUAL's raw colours"}
LABELS = {"Colour", "Colours", "Grey", "Greys", "Backwards", "Unlabelled", "Neighbours", "Centre"}   # texts of one word in programs that are shown

# Quoted words of people, read one by one, after which a comma or period goes inside the marks. All others stay outside and are listed by
# --report: words read from videos, titles, names of buttons and single words have to stand exactly as they are
QUOTED = set("""absolutely the same sample as heard in DEPTH and ZUFCHO
absolutely the same sample as heard in [[depth]] and [[zufcho]]
the extended DEPTH composite included in HARVEST
started about 11 hours ago, with four out of sequence videos on it
around 216-217hz
just a shortened version of ♐RE-DELOCK
is definitely the sound for SQEN
crackling loop
unhuman
there is nothing here
sometimes skipping 1
is also present on ROOT
both pieces are one package
Canadian north I believe
I think it's randomly generated
I think used as a test
a bit of datamoshing
a few inclusions of hidden details
a fragment of what could be a voice, but that would require denoising
a generated tone
a gradient of purple and white that moves in random patterns from top to bottom in a loop
a message from the stars
a mosaic of the brill images
a pixel from a bigger image
a ragtime-type tune
a really bad flute, or a Floppy Disk Drive
a sort of hammer shape
able to provide the original unedited source for brill, lock and golden
anyone else posting anything currently isn't me
apply audio file at random from folder X
as a file with data stored inside it
at least most of it
awesome violin music
being played at multiple speeds
built up shapes
completely unrelated to the project
could mean anything or nothing at all
data is hidden somewhere in the audio
definetly some kind of phase shift keying
designed to be a depiction of comets entering the atmosphere
designed to have more definable human detail
distorted with displacement noise
each frame was a pixel from a bigger image
every spot is covered
fairly equally distributed
flat diagonal shape
for violating YouTube's policy on spam, deceptive practices, and scams
four pixels alternating
grinding data-transmission type sound
heavily modified picture of the sun
how the lines are continuous with each other
ideas in one image
implies ½ of the picture is only ever seen
it does sound read and in stanzas
like a bunny from one angle
look at the sound not as audio, but as a file with data stored inside it
looks like an edit
match previous ones exactly, and YouTube doesn't allow you to re-upload identical videos
might be a statue
moth-shaped I think
noises, perhaps some kind of data streams
not a synthesized voice
not as audio, but as a file with data stored inside it
or at least not American
or others have recovered
outsider art, some puzzle some arg
partial in top right corner
perhaps some kind of data streams
possibly in a loop
seems to darken every second or so
separate ideas in one image
similar to delock, albeit more distorted
similar, but not the same
small square of multicolored pixels
sneaky semicircle ♐ icon in the bottom left
some are even black
some of the top questions
some sort of handshake or message header
something else among the noise
spam, gaming, misleading content or other Terms of Service violations
speckled across whole image & partial in top right corner
started from image of Saturn's belt it seems
started from image of aerial terrain (Canadian)
started from image of large text (yes, there are Stabilitory Newing composites)
static background picture
still hard to understand
the last couple weeks
the left channel is a square wave merged with the right channel's audio
the outline of some cubes
the rhythm of the words, and the regular pauses, sound like someone reading a poem
the same flickering thing
the same song
the same song with different distortion
the same underlying data
the script might not check to see if the upload is successful
to a readable image format or maybe even an executable file
to see if people will watch something truly weird and unknowable
to see if that might correspond with letter frequencies in different languages
truly weird and unknowable
two separate 'lobes'
various built up shapes, distorted with displacement noise
very, very similar
wasn't consistent enough to do much good
we've locked on
were reversed, purposefully
where it stutters a bit
white dots on a pulsing purple background
with just black or white
would act as a key
yes, there are Stabilitory Newing composites
you got pretty much what the project had to offer
a counterpoint
a copycat
glitchy sounds
rather coincidental
static, indefinitely
fully satisfied
any pen-testing/hacking/clandestine goals of any kind
an occasional hint/theme to get you on the path
a message from the stars/aliens
a nice and clear handshake at 490 Hz, both at the beginning and end
basically just the first 5,000 frames of BRILL
a fairly conventional dixieland/ragtime record
a homesick intelligence longing for wherever it came from/was used to
3D composite bands
layered noise/patterns
layered noise/patterns, started with image of boat
layered noise/patterns, started from spiral shape looking a bit like the Golden Record
layered noise/patterns, started from image of desert
layered noise/patterns, started from image of aerial terrain (Canadian)
layered noise/patterns, likely from scratch
layered noise/patterns, includes modified Golden Record
to upload the most number of YouTube videos ever (at least 1 million)
entirely random
a bit of datamoshing/encoding errors thrown in
terrain details as 3D (I believe)
3D scene of terrain/valley (& trees?)
3D scene of eyeball shaped object/half sphere within a sphere
2D layering
almost there
designed to be weird/mysterious
one tone-burst from 0:46 to 1:01
disguised as 3 interleaved 99x99 images in a trench coat
disoriented
distorted
heavily modified
the same 2x2 pixel patterning as the original DEPTH
100% a blatant sample of windowlicker
a variation of two of the patterns in the FEND series
almost sounds like the audio from ♐ZUFCHO
a lot of static/wind noise if you amplify it
a Gaussian/edge detection filter
I think this & ♐MOTH were reversed, purposefully
which could only happen at 25 fps
might all be separate series/images
""".strip().split("\n"))

PAGE_FIELDS = "also title summary shows menu channel held finds tags family evidence".split()
CITE_FIELDS = "says|place|why|inputs_said"
JSON_FIELDS = "title|name|unit|text|label|group|about|note"
TABLE_COLUMNS = {"claims.tsv": ("subject", "claim", "degree", "steps", "missing"), "checks.tsv": ("shows", "expected", "control"), "coverage.tsv": ("part", "note")}

# ---- exact places in programs ------------------------------------------------
_US, _GB = "'en-US', { hourCycle: 'h23', ", "'en-GB', { "
EXACT = {
    "wiki/build.py": [
        ('d.strftime("%A, %-d %B %Y")', 'd.strftime("%A, %B %-d, %Y")'), ('d.strftime("%A, %-d %B")', 'd.strftime("%A, %B %-d")'),
        ("""f"{int(d[8:10])} {'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(d[5:7]) - 1]} {d[:4]}\"""", """f"{'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(d[5:7]) - 1]} {int(d[8:10])}, {d[:4]}\""""),
        # a heading of the test log may now have its old address behind it
        (r"""name = html.unescape(re.sub(r"[*`]", "", unlinked(parts[i]))).strip()""", r"""name = html.unescape(re.sub(r"[*`]| *<span[^>]*></span>", "", unlinked(parts[i]))).strip()"""),
        ("""rows += f'</ul><h3 id="{folder}-{slug(p["under"])}">{esc(p["under"])}</h3><ul class="pages">'""", """rows += f'</ul><h3 id="{folder}-{slug(p["under"])}">{esc(p["under"])}{'<span id="disputed-text-hidden-in-colours"></span>' if p["under"] == "Text hidden in colors" else ""}</h3><ul class="pages">'"""),
        ('    tag_pages()\n', '    tag_pages()\n    write("/wiki/tag/text-in-colours", forward("text-in-colors", "Tag: text in colors"))   # the address until the change to American spelling\n'),
    ],
    "wiki/cites.py": [(':%-d %B %Y}', ':%B %-d, %Y}')],
    "wiki/checks.py": [('return {(f.stem, l[4:].strip()): n for f in', 'return {(f.stem, re.sub(r" *<span[^>]*></span>", "", l[4:]).strip()): n for f in')],
    "analysis/reconcile/count.py": [('l[4:].strip()) for f in', 're.sub(r" *<span[^>]*></span>", "", l[4:]).strip()) for f in')],
    "wiki/views.py": [('" ".join(map(str, ([d[2]] if len(d) > 2 else []) + [MONTHS[d[1] - 1]] + ([d[0]] if full else [])))', '" ".join([MONTHS[d[1] - 1]] + ([str(d[2]) + "," * full] if len(d) > 2 else []) + ([str(d[0])] if full else []))')],
    "tools/tone_check.py": [(r'rf"(?:\d{{1,2}} )?(?:{MONTH})(?: \d{{4}})?|', r'rf"(?:\d{{1,2}} )?(?:{MONTH})(?: \d{{1,2}}(?!\d)(?:, \d{{4}})?| \d{{4}})?|')],
    "wiki/assets/clipwall.js": [("toLocaleString(" + _GB + "timeZone: 'UTC', day", "toLocaleString(" + _US + "timeZone: 'UTC', day")],
    "wiki/assets/gallery.js": [("toLocaleDateString('en-GB'", "toLocaleDateString('en-US'")],
    "wiki/assets/timeline.js": [("toLocaleString(" + _GB + "timeZone: 'America/New_York'", "toLocaleString(" + _US + "timeZone: 'America/New_York'"),
        ("toLocaleString(" + _GB + "timeZone: 'UTC', day: 'numeric', month: 'long'", "toLocaleString(" + _US + "timeZone: 'UTC', day: 'numeric', month: 'long'"),
        ("toLocaleString(" + _GB + "timeZone: 'UTC', ...f }", "toLocaleString(" + _US + "timeZone: 'UTC', ...f }"),
        ("toLocaleString(" + _GB + "timeZone: 'UTC', day: 'numeric', month: 'short'", "toLocaleString(" + _US + "timeZone: 'UTC', day: 'numeric', month: 'short'"),
        ("toLocaleString(" + _GB + "timeZone: 'UTC', ...m % 12", "toLocaleString(" + _US + "timeZone: 'UTC', ...m % 12")],
    "wiki/assets/search.js": [
        ("const SAME = { color: 'colour', colors: 'colour', gray: 'grey', center: 'centre', unfavourable: 'unfavorable', audio:", "const SAME = { audio:"),
        ("const letter = c =>", "// The wiki is written in American English. A word typed in British spelling is looked up in the American one.\n"
         "const US = [[/\\b(re|un)?(col|neighb|fav|behavi|hon|lab)our/g, '$1$2or'], [/\\bunfavour/g, 'unfavor'], [/\\bgrey/g, 'gray'], [/\\bcentre(?=s?\\b)/g, 'center'], [/\\bcentr(?=ed\\b|ing\\b)/g, 'center'], [/\\b((?:centi|milli|kilo)?met|lit)re(?=s?\\b)/g, '$1er'],\n"
         "  [/\\bcatalogue/g, 'catalog'], [/\\blicence/g, 'license'], [/\\bprogramme(?=s?\\b)/g, 'program'], [/\\bartefact/g, 'artifact'], [/judgement/g, 'judgment'], [/\\banalys(?=e[dr]?\\b|ing\\b)/g, 'analyz'], [/\\blearnt\\b/g, 'learned'],\n"
         "  [/\\b(un)?(label|model|level|cancel)l(?=ed|ing)/g, '$1$2'], [/\\b(recogn|normal|summar|synchron|synthes|organ|real|character|random|visual|equal|styl)is(?=e|ing|able|ation)/g, '$1iz'], [/\\b(to|back|for|after|up|down|in|out|on)wards\\b/g, '$1ward'], [/\\bfull stop/g, 'period']];\n"
         "const american = s => US.reduce((t, [a, b]) => t.replace(a, (...m) => b.replace(/\\$(\\d)/g, (_, n) => m[n] ?? '')), s);\nconst letter = c =>"),
        (".replace('unfavourable', 'unfavorable').trim();", ".trim();"),
        ("let said = typed.trim().toLowerCase()", "let said = american(typed.trim().toLowerCase())"),
    ],
    "viewer/descriptions.py": [('for f in sorted((site / "tag").glob("*.html")):', 'for f in sorted(f for f in (site / "tag").glob("*.html") if "<title>Moved: " not in f.read_text(encoding="utf-8")):')],
    "viewer/clouds.py": [('unit="colours"', 'unit="colors"')],
    "viewer/web/3d.js": [("this.short ? 'colours' : this.item.unit", "this.short ? 'colors' : this.item.unit"), ("colours: 'Colour' }", "colors: 'Color' }"), ("it.unit === 'colours' ?", "it.unit === 'colors' ?")],
}
EXCEPT = {   # strings of programs that look like text and are names
    "tools/log_entry.py": ["original letters colours pictures sizes dots single-videos sound soundtracks files"],
    "wiki/cites.py": ["Text hidden"],
    "wiki/videolist.py": ["The 10 April series", "colour chart"],   # words of analysis/compared-page/series.csv
}

# ---- one text ------------------------------------------------------------------
class Text:
    """A text in which some parts are covered by one sign each, so that no rule sees them. Signs of the second kind may stand between a date and its comma."""
    def __init__(self, s):
        self.s, self.kept, self.at = s, [], {}
    def cover(self, pattern, group=0, closing=False, unless=None):
        def put(m):
            whole, part = m[0], m[group]
            if not part or unless and unless(part): return whole
            key = (part, closing)
            if key not in self.at:
                self.at[key] = chr((0x100000 if closing else 0xF0000) + len(self.kept)); self.kept.append(part)
            a = m.start(group) - m.start(); return whole[:a] + self.at[key] + whole[a + len(part):]
        self.s = (re.compile(pattern) if isinstance(pattern, str) else pattern).sub(put, self.s)
    def open(self):
        s = self.s
        while re.search("[\U000F0000-\U0010FFFF]", s):
            s = re.sub("[\U000F0000-\U0010FFFF]", lambda m: self.kept[ord(m[0]) & 0xFFFF], s)
        return s


COVERED = "[\U000F0000-\U000FFFFF]"
CLOSING = "[\U00100000-\U0010FFFF]"
DAYS = r"\d{1,2}"
LIST = rf"{DAYS}(?:(?:, {DAYS})* (?:and|or|to) {DAYS}|[–/-]{DAYS}(?: (?:and|or) {DAYS})?)?"
DATE = re.compile(rf"(?<![\w.,:/–−+-])(?P<days>{LIST})(?P<gap> |&nbsp;)(?P<month>{MONTH}|{SHORT})\b(?P<year>,? \d{{4}}(?!\d))?(?!-)")
AFTER = re.compile(rf"(?P<close>(?:\*\*|\*|\]\]|\]| ?{CLOSING})*)(?P<next>[ \n]+(?:[#*>] *)?(?=[\w\"“‘'(\[*♐⊕{COVERED[1:-1]}])|(?=$|.))", re.S)
COUNTED = re.compile(r"(?:\b(?:[Ss]easons?|[Vv]ersions?|[Rr]ows?|[Ff]rames?|[Pp]arts?|[Ss]teps?|[Tt]ests?|[Pp]ages?|[Nn]umbers?|[Pp]ieces?|[Rr]ounds?|[Cc]lips?)|\b[A-Z][A-Z]+[A-Z*]*) $")
FROM = re.compile(r"(?:^|[(|\n>*:;\[]|\b(?:[Oo]n|[Ff]rom|[Bb]etween|[Oo]f|[Tt]o|[Bb]y|[Uu]ntil|[Tt]he|[Dd]ated|and|[Aa]bout|[Aa]round|[Bb]efore|[Aa]fter|[Oo]ver|or|is|was|not)|,|[.|])\s*[\U000F0000-\U0010FFFF]?$")


def american_date(s, seen):
    """The dates of a text. A list or a range of days keeps its form: "24 and 25 December" becomes "December 24 and 25"."""
    out, at = [], 0
    for m in DATE.finditer(s):
        if m.start() < at: continue
        days, before = m["days"], s[max(0, m.start() - 40):m.start()]
        numbers = [int(x) for x in re.findall(r"\d+", days)]
        begin = m.start()
        if len(numbers) > 1 and (not FROM.search(before) or numbers != sorted(set(numbers)) or numbers[-1] > 31):
            seen("read", f"a list of days, of which only the last was taken for a date: {before[-25:]}{m[0]}")
            begin, days = m.end("days") - len(str(numbers[-1])), str(numbers[-1]); before = s[max(0, begin - 40):begin]; numbers = numbers[-1:]
            if days != m["days"][-len(days):]: continue
        if not 1 <= min(numbers) <= max(numbers) <= 31: continue
        if COUNTED.search(before):
            seen("read", f"a number that may not be a day: {before[-25:]}{m[0]}"); continue
        out.append(s[at:begin])
        if w := re.search(r"\b(Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day $", s[at:begin]): out[-1] = out[-1][:-1] + ", "
        text, at = f"{m['month']} {days}", m.end()
        tail = AFTER.match(s, m.end())
        goes_on = tail["next"] and not s.startswith("(", tail.end()) and not re.match(r"only\b", s[tail.end():]) and not re.match(r"(?:UTC|GMT)\b", s[tail.end():]) and not re.match(r"\n\s*(?:\n|[-|#>]|\d+\. |[A-Z*])", s[tail.start("next"):])
        if m["year"]:
            text += ", " + m["year"].strip(" ,")
            seen("date with a year")
            comma = goes_on
        else:
            seen("date without a year")
            comma = goes_on and re.match(r"\d", s[tail.end():])
        if comma:
            text += tail["close"] + ","; at = tail.end("close"); seen("comma after a date")
        out.append(text)
    return "".join(out) + s[at:]


def american_word(w):
    """The American form of one word, or None."""
    low = w.lower()
    for p, r in WORDS:
        if m := p.fullmatch(low):
            new = r(m) if callable(r) else m.expand(r)
            return None if new == low else new.upper() if w.isupper() and len(w) > 1 else new[0].upper() + new[1:] if w[0].isupper() else new
    return None


def convert(s, seen, own=False, path=True):
    """A piece of running text. own: words in quotation marks are this project's as well."""
    def inside(m):
        if m[2] not in QUOTED: return m[0]
        seen("comma or period inside quotation marks"); return m[1] + m[2] + m[4] + m[1]
    s = re.sub(r'(\\?")([^"\\\n]+)(\\?")([,.])(?![\d.])', inside, s)
    t = Text(s)
    t.cover(re.compile(r"^(?:```|~~~).*?^(?:```|~~~)", re.S | re.M))
    t.cover(r"`[^`\n]*`")
    t.cover(r"\{count:[^{}]*\}")
    t.cover(re.compile(r"<(?:style|script)\b.*?</(?:style|script)>", re.S))
    t.cover(r"\bdata-(?!h\b)[\w-]+(?==)")   # names of attributes, which the scripts read
    t.cover(r"""(?<=[\s"'])(?:id|class|href|src|style|value|for|name|data-[\w-]+|key)=\\?("[^"<>]*?"|'[^'<>]*?')""")   # attributes, also in a tag that a program puts together
    t.cover(r"</?(?!(?:[a-z]+)(?:[^<>]*?)(?: title| alt| aria-label| placeholder| data-h)=)[a-zA-Z][^<>\n]*>|<!--.*?-->", closing=True)
    t.cover(r"\[@[\w, -]+\]", closing=True)
    t.cover(r"\]\([^()\s]*(?:\([^()\s]*\)[^()\s]*)*(?: \"[^\"]*\")?\)", closing=True)
    t.cover(r"https?://[^\s)|>\"'\]]+")
    t.cover(r"\[\[[^\]|]+\|")
    t.cover(r"\[\[[^\]|]+(?=\]\])")
    t.cover(r"(?m)^::\w+[ \t]+[^|\n]*")
    for k in KEEP: t.cover(re.escape(k))
    if not own:
        def ours(q):
            return q.strip('\\"“”') in OWN
        t.cover(r'(?<![\w"\\])\\"(?=\S)[^"\n]{1,600}?\\"(?!\w)', unless=ours)
        t.cover(r'(?<![\w"])"(?=\S)[^"\n]{1,600}?"(?!\w)', unless=ours)
        t.cover(r"“[^”\n]{1,600}”", unless=ours)
    if path:   # names of files and folders, options, and names with _ in them
        t.cover(r"(?<![\w])(?:[~.\w*♐⊕-]*/)+[\w.*{}@#%+-]*\w(?=/?)", unless=lambda p: not re.search(r"[_.\d#*]|^(?:analysis|checks|wiki|viewer|tools|sources|transcripts|findings|one-offs|clips|series|all|models)/|/.*/", p))
        t.cover(r"(?<![\w-])--?[a-z][\w-]*(?:=\S+)?")
        t.cover(r"\b\w*_\w+(?:\.\w+)?|\b[\w-]+\.(?:py|c|js|mjs|css|html|json|tsv|csv|txt|png|jpe?g|webp|gif|npz|npy|md|mp[34]|webm|mkv|wav|bin|zip|yaml|sh|obj|uasset|rgb|dots)\b")
        t.cover(r"(?<!\w)=[a-z0-9]+(?:-[a-z0-9]+)*")
    s = t.s
    for kind, p, r in PHRASES:
        def phrase(m, kind=kind, r=r):
            seen(kind); return r(m) if callable(r) else m.expand(r)
        s = p.sub(phrase, s)
    def word(m):
        new = american_word(m[0])
        if new is None: return m[0]
        seen("spelling", f"{m[0].lower()} > {new.lower()}"); return new
    s = re.sub(r"(?<![\w%\\{])(?:\\[nt])?[A-Za-z]+(?![\w(]|\.\w)", lambda m: m[0][:2] + word(re.match(r".+", m[0][2:])) if re.match(r"\\[nt]\w", m[0]) else word(m), s)
    s = american_date(s, seen)
    t.s = s
    return t.open()


# ---- pages -----------------------------------------------------------------------
def split_page(s):
    m = re.match(r"---\n(.*?\n)---\n", s, re.S)
    return (m[1], s[m.end():]) if m else ("", s)


def header(s, seen):
    out, key = [], None
    for l in s.split("\n"):
        m = re.match(r"([a-z_]+):(\s*)(.*)$", l)
        if m: key, lead, value = m[1], l[:m.start(3)], m[3]
        else: lead, value = re.match(r"(\s*(?:- )?)", l)[1], None; value = l[len(lead):]
        if key not in PAGE_FIELDS or not value or key == "evidence" and "|" not in value:
            out.append(l); continue
        if key == "evidence": a, b = value.split("|", 1); out.append(lead + a + "|" + convert(b, seen)); continue
        whole = len(value) > 1 and value[0] == value[-1] == '"'
        inner = value[1:-1] if whole else value
        if whole or not re.match(r"['\[{]", inner):   # 'word' was written for want of a second kind of mark
            def double(m):
                seen("single quotation marks"); return f'\\"{m[1]}\\"' if whole else f'"{m[1]}"'
            inner = re.sub(r"(?<![\w'\\])(?<!^)'(?=\S)([^'\"\n]{1,60}?)'(?![\w'])", double, inner)
        new = convert(inner, seen)
        if not whole and re.search(r": |^[\"']| #", new) and not re.search(r": |^[\"']| #", inner): raise SystemExit(f"header not valid after the change: {l}")
        out.append(lead + (f'"{new}"' if whole else new))
    return "\n".join(out)


def body(s, seen, name=""):
    """The text of a page. Blockquotes are other people's words, except the notes "Done again" and "Result now" in the test log."""
    out, code = [], False
    parts = re.split(r"(?m)^(```.*?^```[ \t]*$)", s, flags=re.S | re.M)
    for i, p in enumerate(parts):
        if i % 2: out.append(p); continue
        lines = p.split("\n")
        for n, l in enumerate(lines):
            if l.lstrip().startswith(">") and not (name.startswith("test-log") and re.match(r"\s*> \*\*", l)) and name != "STYLE": continue
            lines[n] = convert(l, seen, own=name == "STYLE")
        out.append("\n".join(lines))
    return "".join(out)


def plain_links(s, titles):
    def link(m):
        target, _, label = m[1].partition("|"); return f'<a href="x">{label or titles.get(target.partition("#")[0], target)}</a>'
    return re.sub(r"\[\[([^\]]+)\]\]", link, s)


def addresses(s, titles):
    """The addresses that wiki/build.py gives to the headings, in order, and those of the folded blocks."""
    import markdown
    m = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "toc", "md_in_html"], extension_configs={"toc": {"permalink": False, "toc_depth": "2-3"}})
    h = m.convert(plain_links(re.sub(r"(?m)^::.*$", "", s), titles))
    heads = [(a, re.findall(r'id="([^"]+)"', b)) for a, b in re.findall(r'<h[2-6] id="([^"]+)"[^>]*>(.*?)</h[2-6]>', h, re.S)]
    have, folds = set(re.findall(r'\bid="([^"]+)"', h)), []
    slug = lambda x: re.sub(r"[^a-z0-9]+", "-", x.lower().replace("*", "star")).strip("-")
    for words in re.findall(r'<details class="data[^"]*">\s*<summary>(.*?)</summary>', h, re.S):
        key = base = "fold-" + (slug(html.unescape(re.sub(r"<[^>]+>", "", words)))[:60].strip("-") or "block"); n = 1
        while key in have: n += 1; key = f"{base}-{n}"
        have.add(key); folds.append(key)
    return heads, folds, set(re.findall(r'\bid="([^"]+)"', h))


def keep_addresses(old, new, before, after, moved, name, seen):
    """Puts the old address behind each heading, folded block and glossary term whose own has changed."""
    if old == new and before == after: return new
    (h1, f1, _), (h2, f2, ids) = addresses(old, before), addresses(new, after)
    assert len(h1) == len(h2) and len(f1) == len(f2), f"{name}: headings changed in number"
    have = ids | set(f2)
    def add(line_end, was, now):
        if was == now or was in have: return ""
        have.add(was); seen("old address kept", f"{name}#{was}"); return f'{line_end}<span id="{was}"></span>'
    heads, folds, code = iter(zip(h1, h2)), iter(zip(f1, f2)), False
    pane = lambda t: "fold-" + re.sub(r"[^a-z0-9]+", "-", re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]|\[([^\]]*)\]\([^)]*\)|<[^>]+>|[`*]", r"\1\2", t).strip().lower())[:60].strip("-")
    panes = iter([pane(x) for x in re.findall(r"(?m)^::data[ \t]+[^|\n]+\|(.*)$", old)])
    lines = new.split("\n")
    for n, l in enumerate(lines):
        if re.match(r"\s*(```|~~~)", l): code = not code
        if code: continue
        if re.match(r"#{2,6} ", l):
            (a, _), (b, _) = next(heads)
            if a != b: moved[f"{name}#{a}"] = f"{name}#{b}"
            extra = add("" if "<span id=" in l else " ", a, b)
            lines[n] = l.rstrip() + extra if extra else l
        elif (m := re.match(r"::data[ \t]+[^|\n]+\|(.*)$", l)) and (was := next(panes)) != (now := pane(m[1])):
            lines[n] = l + add(" ", was, now)
        elif m := re.search(r'<details class="data[^"]*"(?: markdown="1")?>\s*(<summary>.*?)</summary>', l):
            a, b = next(folds); extra = add(" ", a, b)
            if extra: lines[n] = l[:m.end(1)] + extra + l[m.end(1):]
    assert next(heads, None) is None and next(folds, None) is None, f"{name}: a heading or folded block was not found in the source"
    if name == "words":
        slug = lambda x: re.sub(r"[^a-z0-9]+", "-", x.lower().replace("*", "star")).strip("-"); was = [m[1] for m in re.finditer(r"(?m)^\*\*([^*\n]+?)\.\*\* +", old)]
        k = iter(was)
        for n, l in enumerate(lines):
            if m := re.match(r"\*\*([^*\n]+?)\.\*\* +", l):
                a, b = (f"term-{slug(html.unescape(x))}" for x in (next(k), m[1])); lines[n] = l[:m.end()] + add("", a, b) + l[m.end():]
    return "\n".join(lines)


# ---- programs, tables and data ---------------------------------------------------------
def prose(s):
    return bool(re.search(r"\s", s.strip())) or s.strip() in LABELS or bool(re.search(r"\s", s) and re.search(r"[a-z]{4}", s))


def python(s, seen, rel):
    """Strings of a Python program that people read: help, messages and labels. Regular expressions and names stay."""
    lines = [0]
    for l in s.splitlines(True): lines.append(lines[-1] + len(l))
    at = lambda p: lines[p[0] - 1] + p[1]
    spans, raw = [], []
    for k in tokenize.generate_tokens(io.StringIO(s).readline):
        if k.type == tokenize.FSTRING_START: raw.append("r" in k.string.lower())
        elif k.type == tokenize.FSTRING_END: raw.pop()
        elif k.type == tokenize.FSTRING_MIDDLE and not raw[-1]: spans.append((at(k.start), at(k.end)))
        elif k.type == tokenize.STRING:
            m = re.match(r"([rbuRBU]*)('''|\"\"\"|'|\")", k.string)
            if "b" in m[1].lower() or "r" in m[1].lower() and len(m[2]) == 1: continue
            spans.append((at(k.start) + m.end(), at(k.end) - len(m[2])))
    return pieces(s, spans, seen, rel)


def script(s, seen, rel):
    return pieces(s, js_strings(s), seen, rel)


def pieces(s, spans, seen, rel):
    out, at = [], 0
    for a, b in spans:
        part = s[a:b]
        if any(x in part for x in EXCEPT.get(rel, ())) or not prose(part): continue
        out += [s[at:a], convert(part, seen, own=True)]; at = b
    return "".join(out) + s[at:]


def js_strings(t):
    """The places of the text in a JavaScript program: strings, and the fixed parts of templates."""
    out, i, n, stack, prev = [], 0, len(t), [], ""
    def template(i):
        a = i
        while i < n:
            if t[i] == "\\": i += 2
            elif t[i] == "`": out.append((a, i)); return i + 1, False
            elif t.startswith("${", i): out.append((a, i)); return i + 2, True
            else: i += 1
        raise SystemExit("a template without an end")
    while i < n:
        c = t[i]
        if t.startswith("//", i): i = t.find("\n", i); i = n if i < 0 else i; continue
        if t.startswith("/*", i): i = t.find("*/", i) + 2; continue
        if c in "'\"":
            j = i + 1
            while t[j] != c: j += 2 if t[j] == "\\" else 1
            out.append((i + 1, j)); i, prev = j + 1, "s"; continue
        if c == "`" or c == "}" and stack and stack[-1] == 0:
            if c == "}": stack.pop()
            i, more = template(i + 1); prev = "s"
            if more: stack.append(0); prev = "("
            continue
        if stack and c in "{}": stack[-1] += 1 if c == "{" else -1
        if c == "/" and (prev == "" or prev in "(,=:[!&|?{};+-*%<>~^" or prev == "word"):
            j, inside = i + 1, False
            while inside or t[j] != "/":
                if t[j] == "\\": j += 1
                elif t[j] in "[]": inside = t[j] == "["
                j += 1
            i, prev = j + 1, "s"; continue
        if c.isalnum() or c in "_$":
            m = re.compile(r"[\w$]+").match(t, i); prev = "word" if m[0] in ("return", "typeof", "case", "of", "in") else "w"; i = m.end(); continue
        if not c.isspace(): prev = c
        i += 1
    return sorted(out)


def web(s, seen, rel):
    """An HTML file: its text, the attributes that are read out or shown, and its scripts."""
    out = []
    for p in re.split(r"(<(script|style)\b[^>]*>.*?</\2>)", s, flags=re.S)[::1]:
        if p in ("script", "style"): continue
        if p.startswith("<script") and "json" not in p[:p.index(">")]:
            a, b = p.index(">") + 1, p.rindex("</"); out.append(p[:a] + script(p[a:b], seen, rel) + p[b:])
        else: out.append(p if p.startswith(("<script", "<style")) else convert(p, seen, own=True))
    return "".join(out)


def yaml_text(s, seen, rel):
    out = []
    def named(t):
        def put(m):
            new = american_word(m[0])
            if new and new != m[0]: seen("spelling"); return new
            return m[0]
        return re.sub(r"(?<![\w./-])[A-Za-z]+(?![\w/-]|\.\w)", put, t)
    for l in s.split("\n"):
        if l.lstrip().startswith("#"): out.append(l); continue
        if "/cites/" in rel:
            l = re.sub(rf'\b({CITE_FIELDS}): "((?:[^"\\]|\\.)*)"', lambda m: f'{m[1]}: "{convert(m[2], seen)}"', l)
            if m := re.match(r"\s+inputs: \[(.*)\]\s*$", l): l = l[:m.start(1)] + named(m[1]) + l[m.end(1):]   # names of inputs, here and where they are defined
            elif m := re.match(r"  ([^:{]+): \{file:", l): l = l[:m.start(1)] + named(m[1]) + l[m.end(1):]
        elif rel.endswith("gallery.yaml"):
            if m := re.match(r'(  - ")(.*)("\s*)$', l):
                f = m[2].split(" | "); l = m[1] + " | ".join(f[:3] + [convert(x, seen, own=True) for x in f[3:]]) + m[3]
            elif m := re.match(r"(  [\w-]+: )(.*)$", l): l = m[1] + (m[2] if re.fullmatch(r"\S+", m[2]) else convert(m[2], seen, own=True))
        else:
            a, bar, b = l.partition(" | "); l = a + bar + convert(b, seen, own=True) if bar else l
        out.append(l)
    return "\n".join(out)


def table(s, seen, rel, moved):
    lines = s.split("\n"); heads = lines[0].split("\t"); want = TABLE_COLUMNS[Path(rel).name]
    for n, l in enumerate(lines[1:], 1):
        c = l.split("\t")
        if len(c) == len(heads): lines[n] = "\t".join(convert(x, seen, own=True) if h in want else x for h, x in zip(heads, c))
    return "\n".join(lines)


def data(s, seen, rel):
    def value(m):
        old = json.loads(f'"{m[3]}"')
        if len(old) > 2000: return m[0]
        new = convert(old, seen, own=True, path=False)
        return m[0] if new == old else m[1] + json.dumps(new, ensure_ascii=False)
    return re.sub(rf'(("(?:{JSON_FIELDS})"): ?)"((?:[^"\\]|\\.)*)"', value, s)


# ---- all files ------------------------------------------------------------------------
def files(root):
    out = []
    for g in ("wiki/pages/**/*.md", "wiki/*.py", "wiki/assets/*.js", "wiki/cites/*.yaml", "wiki/gallery.yaml", "wiki/sounds.yaml", "wiki/STYLE.md", "README.md",
              "viewer/web/*.html", "viewer/web/3d.js", "viewer/web/cloud.js", "viewer/web/3d.json", "viewer/descriptions.yaml", "viewer/descriptions.py", "viewer/clouds.py", "viewer/timeline.py", "viewer/wall.py", "viewer/timeline/uploads.json", "viewer/timeline/wall.json",
              "checks/*/checks.tsv", "checks/*/*.py", "tools/*.py", "tools/*.mjs", "analysis/reconcile/count.py", "analysis/proof-chains/make.py", "analysis/proof-chains/claims.tsv",
              "analysis/compared-page/table.html", "analysis/coverage/table.html", "analysis/coverage/coverage.tsv", "analysis/second-channel-page/table.html", "analysis/second-channel-page/table.py", "analysis/soundtracks-page/table.html", "analysis/soundtracks-page/table.py",
              "analysis/**/*.model.json"):
        out += sorted(root.glob(g))
    return [f for f in dict.fromkeys(out) if f.is_file() and not f.is_symlink() and f.name != "american.py"]


@cache
def cited_programs(root):
    """SHA-256 of the programs whose run is cited. A changed program would no longer be the one that was run."""
    return set(re.findall(r"program_sha256: *([0-9a-f]{64})", "".join(f.read_text(encoding="utf-8") for f in (root / "wiki/cites").glob("*.yaml"))))


def titles_of(texts):
    out = {}
    for rel, s in texts.items():
        if rel.startswith("wiki/pages/"):
            m = re.search(r"(?m)^title: *(.*)$", split_page(s)[0]); out[Path(rel).stem] = m[1].strip().strip('"').replace('\\"', '"') if m else Path(rel).stem
    return out


class Work:
    """Everything that would change. texts: before; new: after."""
    def __init__(self, root, only=None):
        self.root, self.count, self.words, self.read, self.kept, self.missing = root, Counter(), Counter(), [], [], []
        every = files(root)
        self.names = [str(f.relative_to(root)) for f in (only or every)]
        need = dict.fromkeys([*self.names, *(str(f.relative_to(root)) for f in every if f.suffix == ".md")])
        self.stamp = {r: (root / r).stat().st_mtime_ns for r in need}
        self.texts = {r: (root / r).read_text(encoding="utf-8") for r in need}
        self.by_file, self.new, moved = defaultdict(Counter), {}, {}
        bodies = {}
        for rel in need:
            self.new[rel] = s = self.texts[rel]
            if rel not in self.names: continue
            self.now, name = rel, Path(rel).name
            if rel.endswith(".py") and hashlib.sha256(s.encode()).hexdigest() in cited_programs(root):
                self.kept.append(rel); continue
            seen = self.seen
            s = self.exact(rel, s)
            if rel.startswith("wiki/pages/"):
                h, b = split_page(s); bodies[rel] = b
                s = (f"---\n{header(h, seen)}---\n" if h else "") + body(b, seen, Path(rel).stem)
            elif name == "STYLE.md": s = body(s, seen, "STYLE")
            elif name == "README.md": s = body(s, seen, "README")
            elif name.endswith(".py"): s = python(s, seen, rel)
            elif name.endswith((".js", ".mjs")): s = script(s, seen, rel)
            elif name.endswith(".html"): s = web(s, seen, rel)
            elif name.endswith(".yaml"): s = yaml_text(s, seen, rel)
            elif name.endswith(".tsv"): s = table(s, seen, rel, moved)
            elif name.endswith(".json"): s = data(s, seen, rel)
            else: raise SystemExit(f"{rel}: not a kind of file that is known here")
            self.new[rel] = s
        before, after = titles_of(self.texts), titles_of(self.new)
        for rel, b in bodies.items():
            self.now = rel; h, now = split_page(self.new[rel]); slim = keep_addresses(b, now, before, after, moved, Path(rel).stem, self.seen)
            self.new[rel] = self.new[rel][:len(self.new[rel]) - len(now)] + slim
        self.moved = moved
        self.follow(moved)
        self.changed = [r for r in self.new if self.new[r] != self.texts[r]]

    def seen(self, kind, more=None):
        if kind == "read": self.read.append((self.now, more)); return
        self.count[kind] += 1; self.by_file[self.now][kind] += 1
        if more and kind == "spelling": self.words[more] += 1

    def exact(self, rel, s):
        for old, new in EXACT.get(rel, ()):
            if new in s: continue
            if old in s:
                self.seen("exact place in a program"); s = s.replace(old, new)
            else: self.missing.append(f"{rel}: neither the old nor the new form was found: {old[:100]!r}")
        return s

    def follow(self, moved):
        """What has to name the present heading of a test: the table of older tests, and the field log: of a citation."""
        logs = [r for r in self.names if re.search(r"/test-log-[\w-]+\.md$", r)]
        rel = "analysis/reconcile/entries.tsv"
        if logs:
            bare = lambda l: re.sub(r" *<span[^>]*></span>", "", l[4:]).strip()
            heads = lambda s: [bare(l) for l in s.split("\n") if l.startswith("### ")]
            to = {(Path(r).stem, a): b for r in logs for a, b in zip(heads(self.texts[r]), heads(self.new[r])) if a != b}
            self.texts[rel] = s = (self.root / rel).read_text(encoding="utf-8"); self.stamp[rel] = (self.root / rel).stat().st_mtime_ns; self.now = rel
            lines = s.split("\n")
            for n, l in enumerate(lines):
                c = l.split("\t")
                if len(c) > 2 and (c[0], c[1]) in to: c[1] = to[c[0], c[1]]; lines[n] = "\t".join(c); self.seen("name of a test in entries.tsv")
            self.new[rel] = "\n".join(lines)
        for r in list(self.new) + [str(f.relative_to(self.root)) for f in (self.root / "wiki/cites").glob("*.yaml")]:
            if "/cites/" not in r: continue
            if r not in self.texts:
                self.texts[r] = self.new[r] = (self.root / r).read_text(encoding="utf-8"); self.stamp[r] = (self.root / r).stat().st_mtime_ns
            def log(m):
                if m[2] not in moved: return m[0]
                self.now = r; self.seen("log: of a citation"); return m[1] + moved[m[2]]
            self.new[r] = re.sub(r'(\blog: *"?)(test-log[\w#-]+)', log, self.new[r])


def not_committed(root, names):
    out = subprocess.run(["git", "-C", str(root), "status", "--porcelain", "-z", "--untracked-files=all", "--", *names], capture_output=True, text=True, check=True).stdout
    return [x[:2] + " " + x[3:] for x in out.split("\0") if len(x) > 3]


# ---- lists for reading ------------------------------------------------------------------
def lists(root, work, folder):
    """Lists that a person decides. Each line: file:line, then the place."""
    folder.mkdir(parents=True, exist_ok=True); out = defaultdict(list)
    def british(s): return [w for w in re.findall(r"[A-Za-z]+", s) if american_word(w)] + re.findall(rf"\b\d{{1,2}} (?:{MONTH})\b", s)
    for rel, s in work.new.items():
        if not rel.startswith("wiki/pages/") and rel not in ("README.md", "wiki/STYLE.md"): continue
        code = False
        for n, l in enumerate(s.split("\n"), 1):
            if l.startswith("```"): code = not code
            if code or l.startswith("names: "): continue
            at, near = f"{rel.removeprefix('wiki/pages/')}:{n}: ", lambda m, k=60: l[max(0, m.start() - k):m.end() + k]
            clear = re.sub(r"\[\[[^\]|]*\||\]\([^)]*\)|https?://\S+|<[^>]*>|`[^`]*`|(?m:^::\w+[ \t]+[^|\n]*)", lambda m: " " if m[0][0] != "]" else "]", l)
            if l.lstrip().startswith(">") and british(clear): out["left-in-blockquotes"].append(at + l.strip()[:300])
            for m in re.finditer(r'\\?"([^"\n]+?)\\?"|“([^”]+)”', clear):
                if british(m[0]): out["left-in-quotation-marks"].append(at + clear[max(0, m.start() - 60):m.end() + 30])
            for m in re.finditer(r'"([^"\n]+)"([,.])(?!\d)', clear):
                ws = re.findall(r"[A-Za-z']+", m[1]); plain = len(ws) > 2 and not re.search(r"[A-Z]{2}|[_\\/<>{}=|]|\d", m[1])
                out["comma-or-period-after-quotation-" + ("words" if plain else "short-or-literal")].append(at + clear[max(0, m.start() - 70):m.end() + 5])
            for m in re.finditer(r"(?<![\w'’])'([^'\n]{2,60})'(?!\w)", clear): out["single-quotation-marks"].append(at + clear[max(0, m.start() - 60):m.end() + 30])
            for m in re.finditer(r"\b(?!(?:in|of|to|for|by|from|on|at|with|under|during|through|after|into|over|about|than|and|or|but|know|shows?|tells?|decides?|unknown|says?|which|before|between|within|without|among|along|above|below|against|across|see|asks?|settles?|determines?|where|both|matter|not|is|are|was|measures?|tests?|tested|exactly|names?) )(\w+) which (?=\w)", clear): out["which-without-comma"].append(at + clear[max(0, m.start() - 50):m.end() + 50])
            for m in re.finditer(r"\b(?:the|this|a) (?:team|community|group|staff|audience|public|press|family|pair|crowd|company|channel|YouTube|Google|Twitter|band|majority|government) (?:are|were|have|do)\b|\b(?:YouTube|Google|Twitter|Microsoft|Epic) (?:are|were|have)\b", clear, re.I): out["collective-nouns"].append(at + clear[max(0, m.start() - 50):m.end() + 50])
            for m in re.finditer(r"\b(?:brackets?|round|tick(?:s|ing)?|got|autumn|shan't|needn't|whether or no|as well|in future|at first sight|half (?:past|an)|disc|discs|dialogue|analyses|torch|flat|zed|aerial|queue|fortnight|surname|likes? of|storey|mitre|any more|for ever)\b", clear):
                if m[0] in ("round", "disc", "discs", "as well", "analyses", "flat", "queue") and not re.search(r"\b(?:round (?:it|them|him|this|that|[A-Z]\w+|\d)|(?:look|looks|show|shows|go|gone|went|been|passed|round and) round|flats)\b", clear[max(0, m.start() - 12):m.end() + 14]): continue
                out["other-usage"].append(at + clear[max(0, m.start() - 50):m.end() + 50])
            for m in re.finditer(r"\[([^\]\[]+)\]\(https?://[^)]*\)", l):
                if (old := l) and british(m[1]): out["left-in-names-of-links"].append(at + m[0][:200])
    for rel, what in work.read: out["dates"].append(f"{rel}: {what}")
    for rel in work.new:   # words of a changed line that stand inside a sentence with a capital: could be a name
        if rel.startswith("wiki/pages/"):
            for a, b in zip(work.texts[rel].split("\n"), work.new[rel].split("\n")):
                for m in re.finditer(r"(?<=[a-z,] )(Gr[e]y|Colou?r\w*|Centre|Neighbour\w*|Catalogue|Licence|Programme|Harbour|Labour|Honou?r)\b", a): out["capital-inside-a-sentence"].append(f"{rel}: {a[max(0, m.start() - 50):m.end() + 50]}")
    pictures = []
    for f in subprocess.run(["git", "-C", str(root), "ls-files", "-z", "--", "analysis", "viewer", "tools"], capture_output=True, text=True).stdout.split("\0"):
        if not f.endswith((".py", ".mjs")) or not (root / f).is_file(): continue
        s = (root / f).read_text(encoding="utf-8", errors="replace")
        if not re.search(r"ImageDraw|matplotlib|\.text\(|<svg|createCanvas|kit", s): continue
        hit = []
        if f.endswith(".py"):
            try:
                for k in tokenize.generate_tokens(io.StringIO(s).readline):
                    if k.type in (tokenize.STRING, tokenize.FSTRING_MIDDLE) and not k.string.startswith(('"""', "r'", 'r"')) and prose(k.string.strip("'\"")) and (w := british(k.string)): hit.append((k.start[0], k.string.strip()[:110]))
            except (tokenize.TokenError, SyntaxError, IndentationError): hit.append((0, "could not be read"))
        used = [str(Path(p).name) for p in (root / f).parent.glob("*.png") if p.name in s or p.stem in s]
        shown = [p for p in used if any(f"{Path(f).parent}/{p}" in t for r, t in work.new.items() if r.startswith("wiki/"))]
        if hit: pictures.append((not shown, f, shown, hit))
    out["programs-that-draw-british-labels"] = [f"{f}   pictures shown on the wiki: {', '.join(shown) or 'none found by name'}\n" + "\n".join(f"    {n}: {x}" for n, x in hit) for _, f, shown, hit in sorted(pictures)]
    out["programs-in-checks-left-as-they-ran"] = work.kept
    out["exact-places-not-found"] = work.missing
    for k, v in out.items(): (folder / f"{k}.txt").write_text("\n".join(v) + "\n", encoding="utf-8")
    pub = Path.home() / ".local/share/ufsc-publish"
    if (pub / "edits.py").is_file(): out["public-copy"] = public(root, work, pub, folder)
    return {k: len(v) for k, v in sorted(out.items())}


def public(root, work, pub, folder):
    """Sentences that the public copy looks for (edits.py, read only) and that would no longer be found."""
    sys.dont_write_bytecode = True; sys.path.insert(0, str(pub)); import edits as E; sys.path.pop(0)
    out = []; new = lambda f: work.new.get(f) if f in work.new else (root / f).read_text(encoding="utf-8", errors="replace") if (root / f).is_file() else ""
    old = lambda f: work.texts.get(f) if f in work.texts else new(f)
    has = lambda s, x: len(x.findall(s)) if isinstance(x, re.Pattern) else s.count(x)
    say = lambda what, f, x: out.append(f"{what}: {f}: {(x.pattern if isinstance(x, re.Pattern) else x)[:200]!r}") if has(old(f), x) and not has(new(f), x) else None
    for f, *c in E.EDITS: [say("EDITS", f, a) for a, _ in c]
    for f, a, z in E.CUT: say("CUT, begin", f, a); z and say("CUT, end", f, z)
    for f, *c in E.LINES: [say("LINES", f, a) for a in c]
    for p, h in E.ENTRIES:
        f = f"wiki/pages/research/{p}.md"; say("ENTRIES", f, f"### {h}\n")
    for c in getattr(E, "CREDIT", ()): say("CREDIT", c[0], c[1])
    over = pub / "overlay/BASE.tsv"
    if over.is_file(): out += [f"overlay: {l.split(chr(9))[0]}: its source changes, so BASE.tsv and the overlay need the same pass" for l in over.read_text().splitlines() if l.split("\t")[0] in work.changed]
    (folder / "public-copy.txt").write_text("\n".join(out) + "\n", encoding="utf-8"); return out


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    how = a.add_mutually_exclusive_group(required=True)
    how.add_argument("--check", action="store_true", help="only say what would change"); how.add_argument("--apply", action="store_true", help="change the files")
    how.add_argument("--report", metavar="FOLDER", type=Path, help="write the lists for reading")
    a.add_argument("files", nargs="*", type=Path); a.add_argument("--lines", action="store_true", help="print every changed line")
    a.add_argument("--force", action="store_true", help="also change files with changes that are not committed"); a.add_argument("--root", type=Path, default=ROOT)
    o = a.parse_args(); root = o.root.resolve()
    only = [(f if f.is_absolute() else root / f if (root / f).is_file() else Path.cwd() / f).resolve() for f in o.files] or None
    known = set(files(root))
    for f in only or ():
        if f not in known: sys.exit(f"{f} is not among the files of this program. See files()")
    work = Work(root, only)
    if o.report:
        for k, n in lists(root, work, o.report).items(): print(f"{n:6}  {o.report / k}.txt")
        return
    dirty = not_committed(root, work.changed) if work.changed else []
    print(f"{len(work.changed)} of {len(work.names)} files {'would change' if o.check else 'to change'}. Changes by kind:")
    for k, n in work.count.most_common(): print(f"{n:7,}  {k}")
    if o.check and not o.files: print("Words:", ", ".join(f"{w} {n:,}" for w, n in work.words.most_common()))
    for x in work.missing: print("NOT FOUND", x)
    if work.kept: print(f"{len(work.kept)} programs stay as they are, because a citation gives their SHA-256")
    if dirty:
        print(f"{len(dirty)} of these files have changes that are not committed:")
        for x in dirty: print("  ", x)
    if o.lines:
        for r in work.changed:
            print(f"--- {r}")
            for l in difflib.unified_diff(work.texts[r].split("\n"), work.new[r].split("\n"), n=0, lineterm=""):
                if not l.startswith(("---", "+++", "@@")): print(l)
    if o.check: return
    if work.missing and not o.force: sys.exit("Nothing was written: an exact place was not found. Bring EXACT up to date, or use --force")
    if dirty and not o.force: sys.exit("Nothing was written. Commit these files first, or use --force")
    late = [r for r in work.changed if (root / r).stat().st_mtime_ns != work.stamp[r]]
    if late: sys.exit(f"Nothing was written: changed by somebody else in the meantime: {', '.join(late)}")
    for r in work.changed:
        f = root / r; part = f.with_name(f.name + ".new"); part.write_text(work.new[r], encoding="utf-8"); part.chmod(f.stat().st_mode); os.replace(part, f)
    if any(r.startswith("wiki/pages/research/test-log") or "reconcile/" in r for r in work.changed):
        text = subprocess.run([sys.executable, "-B", "analysis/reconcile/count.py"], cwd=root, capture_output=True, text=True, check=True).stdout
        (root / "analysis/reconcile/count.txt").write_text(text, encoding="utf-8")
    print(f"{len(work.changed)} files written. Now: python3 -B wiki/build.py")


if __name__ == "__main__":
    main()
