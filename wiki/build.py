#!/usr/bin/env python3
"""Build the wiki: wiki/pages/**/*.md -> wiki/_site/*.html, and add its files to viewer/routes.json.

Run viewer/rebuild.sh to rebuild everything, or this file alone. The server sees the new build
within a second, without a restart. `--check` only reports problems and never touches the live site.
See STYLE.md for how pages are written.
"""
with open(__file__, "rb") as f_:   # first of all, so that it is the text now running: md() keeps its results only as long as this file is the same
    PROGRAM = f_.read()
import csv, fcntl, gzip, hashlib, html, io, itertools, json, math, mimetypes, os, re, shutil, subprocess, sys
from functools import cache
from pathlib import Path
from urllib.parse import quote, unquote

import markdown, pygments, yaml
for kind_, end_ in ("image/webp", ".webp"), ("audio/x-wav", ".wav"), ("audio/x-flac", ".flac"), ("video/x-matroska", ".mkv"):   # not every system and Python has these, or by these names
    mimetypes.add_type(kind_, end_)
import views   # the timeline and the wall of clips
import checks  # numbers written by hand, the list of tests, private words
import chains  # from each claim to its proof
import parts   # the single pictures in a joined one
import videolist   # the page "All videos"
import names as othernames   # other names of the pages, and where they lead
import cites   # citations, the box "Check this page", addresses that must last
sys.path.append(str(Path(__file__).resolve().parent.parent / "tools"))
import american   # the rules of American spelling, for descriptions that stand in programs
from pygments import highlight
from pygments.formatters import HtmlFormatter
from pygments.lexers import get_lexer_for_filename, TextLexer
from pygments.util import ClassNotFound
import pygments.plugin

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
LIVE_SITE, DOCS = HERE / "_site", ROOT / "sources/community-wiki/docs"
SITE = HERE / f"_building-{os.getpid()}"  # swapped into place once complete, so the live site never sees half a build
REMOTE = ROOT / "sources/community-wiki-remote-images"
LIVE = "https://www.unfavorablesemicircle.com/"
SECTIONS = [  # folder or name of its guide, name, one line for the home page and the section's own page. It may hold [[links]]
    ("start", "Introduction", "[[what-is-this|What the videos are]], a [[words|glossary]], the [[history|course of events]], and how the videos were made and are decoded"),
    ("findings", "Findings, open problems", "[[findings|What has been found]], with the certainty of each result, [[words-found|every hidden word]], and the [[ledger|open problems]]"),
    ("series", "All videos and downloads", "[[series|Every series]] with its dates and state, the [[composite-gallery|gallery of composites]], the [[clip-wall|wall of clips]], the [[timeline-viewer|timeline viewer]], and where the [[downloading|files can be downloaded]]"),
    ("first-channel", "First channel", "April 2015 to February 2016: 88,282 videos, among them the numbered clips, LOCK, DELOCK and BRILL. [[first-channel|Overview]]"),
    ("second-channel", "Second channel", "February 2016 to September 2017: 321 videos, among them BROTHER, HARVEST and MOTH. [[second-channel|Overview]]"),
    ("twitter", "Twitter", "2016 to 2017: more than 90,000 short videos, most of them one pixel of a larger picture or one spoken letter. [[twitter|Overview]]"),
    ("stabilitory-newing", "Stabilitory Newing", "The parallel channel of 2016 and 2017: its own BROTHER, BELT and RATE. [[stabilitory-newing|Overview]]"),
    ("disputed", "Other channels, some disputed", "The [[third-channel|third channel]], which may not be by the original creator, the [[ot-channel|OT channel]], which is accepted and was long taken for a copy, and imitations by other people"),
    ("families", "Families of videos", "Videos from different places that share a picture, a sound or a method, with the evidence for each link"),
    ("pictures", "Pictures", "[[composites|How a picture is recovered]], flat or in three dimensions, the true sizes of the pictures, and those found by this project"),
    ("sound", "Sound", "[[soundtracks|What every soundtrack is]], the voice and its letters, computer files played as sound, a hidden poem, and a buzz of one second that returns in many videos"),
    ("creator", "The creator", "What the creator wrote and did: the Google+ posts, the [[answers|answers of 2022]] and their tests, and how the videos were posted"),
    ("ideas", "Theories, names, astrology", "[[theories|Theories]], references, and what the names might mean"),
    ("research", "Methods, programs, credits", "[[how-this-project-works|How this project works]], results that [[repeat|a reader can repeat]], failed attempts, the [[tools|viewers and programs]], all files, and the [[credits|people]] who did the work"),
    ("test-log", "Tests and their results", "[[test-log|Every test]] with its question, method and result, and [[coverage|what was tried on which video]]"),
]
CAPTIONS = {"first-channel": "Videos by channel", "families": "Subjects", "research": "Research"}   # the menu shows these words above the section
HEADER = (("/viewer", "Player"), ("/viewer#composites", "Composite maker"), ("/3d", "3D viewer"), ("/wiki/sound-viewer", "Sound viewer"))   # the tools that open any video. A wiki page among them is not in the menu a second time
TOOLS = (   # those of the header that are no page of pages/, for the search: address, title, what it does, other names
    ("/viewer", "Player", "Plays the longer videos and the numbered series, with sharp pixels and fast seeking.", ["video player"]),
    ("/viewer#composites", "Composite maker", "Turns a video into a picture, one pixel per frame, in rows of any width.", ["picture maker"]),
    ("/3d", "3D viewer", "Shows the colors of a video as positions in space, which can be turned.", ["3d models viewer"]),
)
CONF = yaml.safe_load((HERE / "repository.yaml").read_text(encoding="utf-8"))
RECENT = bool(CONF.get("activity"))   # with "Recent activity", or without it, as in the public copy
SINCE = CONF.get("activity_from")   # the first commit that the page lists
FAMILIES = {  # the groups of each section, in menu order. A page joins one with "family:". (The pages in pages/families/ are something else: see kin().) The section's guide has none and stays on top
    "first-channel": ("The numbered videos", "LOCK and its relatives", "BRILL, also on the second channel", "Other videos"),
    "second-channel": ("LOCK and its relatives", "The BRILL picture again", "3D shapes", "Pictures", "Voices and songs", "Pulses, lines and noise", "The end"),
    "twitter": ("One letter per clip", "Clips of static", "Other pictures", "Second account (disputed)"),
    "disputed": ("Third channel: text in colors", "Third channel: pictures and shapes", "Third channel: lost videos", "The second Twitter account", "The OT channel", "Copies and tributes"),
}
OLD_GROUPS = {   # sections that had groups before, whose old addresses on "Find a page" still lead to the section: section -> the groups it took over
    "start": ("start-videos-and-dates", "start-how-the-videos-were-made"), "findings": ("start-results", "research-questions-and-overviews"), "series": ("start-checks-and-files", "pictures-what-came-out"), "first-channel": ("first-channel-brill",), "twitter": ("twitter-picture-series", "twitter-single-videos-and-tweets"),
    "pictures": ("pictures-how-it-works",), "sound": ("sound-the-voice", "sound-files-played-as-sound", "sound-other-sounds-and-searches"), "research": ("research-files-and-tools", "research-people-and-method"), "test-log": ("research-test-logs",), "disputed": ("disputed-other-videos", "disputed-text-hidden-in-colours", "disputed-text-hidden-in-colors", "disputed-pictures-and-shapes", "disputed-lost-videos"),
}
TAGS = {  # every tag there is, by kind. STYLE.md says what each one means
    "Same picture": ("LOCK picture", "BRILL picture", "HARVEST picture"),
    "Hidden pictures and shapes": ("one pixel per clip", "one pixel per frame", "picture from bars", "stacked frames", "3D shape", "two pictures in one", "edges that join", "text in a picture", "text in colors"),
    "On the screen": ("still picture", "moving picture", "short clips"),
    "What you hear": ("speech", "voice says letters or numbers", "spoken words", "known song", "text in the sound", "computer file as sound", "game file", "the poem", "handshake", "static", "sound used again", "sound not explained", "silent"),
    "How it was made": ("Blender", "chosen at random"),
    "How we know": ("found by the community", "found by this project", "first published by mnat", "in the 2022 answers"),
    "Accounts and authorship": ("lost videos", "nothing held", "disputed author", "who made it", "accounts", "creator's words", "copies and fakes"),
    "Kind of page": ("start here", "dates", "method", "tables and lists", "interactive"),
}
VIDEOS = ("first-channel", "second-channel", "twitter", "stabilitory-newing", "disputed")   # the sections of single videos and series, which stand first on the page of a tag
OLD_TAGS = {"other speech": "speech", "the voice": "voice says letters or numbers", "Unreal Engine file": "game file"}   # former name -> present one. Addresses with the old name lead on, both /wiki/tag/NAME and /wiki/all?tag=NAME
# Community pages that are deliberately not reproduced. The reason is shown on the credits page.
SHORTENED = {"unfavorablesem_AMA": ", and that three questions about particular people are left out"}
WITHHELD = {"withheld_1": "shows a photo and personal details of someone who may be a private person"}
# Series of very short clips, one file each. They are too many for the player, so pages play them directly from the saved archives.
# page address: (title, folder, pattern that finds the number in a file name, how many were posted, what the voice says)
SAVED = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive/Twitter/"
CLIPS = {
    "el": ("♐EL", SAVED + "EL series", r"♐EL (\d+)\.mp4", 4891, "twitter/el.csv"),
    "ria": ("♐RIA", SAVED + "RIA series", r"♐RIA (\d+)\.mp4", 625, "twitter/ria.csv"),
    "lee": ("♐LEE", SAVED + "LEE series", r"♐LEE (\d+)\.mp4", None, "twitter/lee.csv"),
    "cab": ("♐CAB", SAVED + "CAB series", r"♐CAB (\d+) - \d+\.mp4", 1024, "twitter/cab-values.csv"),
    "mul": ("♐MUL", SAVED + "MUL series", r"♐MUL (\d+) - \d+\.mp4", 4096, "twitter/mul-values.csv"),
    "april-10": ("♐", SAVED + "April 10 Twitter series", r"♐(\d+)\.mp4", 932, "twitter/april-10.csv"),
    "nil": ("♐NIL", SAVED + "NIL series", r"♐NIL (\d+)\.mp4", 30663, "twitter/nil.csv"),
    "point": ("POINT", SAVED + "POINT series", None, 5819, "twitter/point-positions.csv"),   # file names are times
    "fmi": ("♐FMI", SAVED + "FMI series", r"♐FMI (\d+)\.mp4", 16, None),
}
FIRST_CLIPS = "archive-org/first-channel-clips/"   # made by tools/unpack_clips.sh
FIRST_CHANNEL = {
    "original-series": "All {} held here, season by season, in the order they were posted. The number is the video's title, and some titles were used more than once: press Enter again for the next one.",
    "brill": "All {} held here. 116 numbers up to 29273 are missing from every copy. Of about 10,850 from 29274 to 40220, only 37067 was saved. 50088 is missing too.",
}
CODE = {".py", ".c", ".sh", ".mjs", ".md", ".txt", ".csv", ".json", ".log", ".go", ".html", ".tsv"}
problems, routes, done = [], {}, set()
used_code = set()   # the files of wiki/_code/ that this build needed
small, unseen = None, set()   # thumbnails of short clips, read only when a list needs them; clips that have none yet
drawing = None   # the page being drawn now
converted = {}   # what md() made in this build: fingerprint of the text -> [HTML, headings]
pygments.plugin.iter_entry_points = cache(pygments.plugin.iter_entry_points)   # or every code file has all installed packages searched for lexers, six times


def tag(data):
    return hashlib.sha256(data).hexdigest()[:16]


def esc(s):
    return html.escape(str(s), quote=True)


def publish(url, path, mime=None):
    """Make one file available at url. Returns the address to link to."""
    if url not in routes:
        with open(path, "rb") as f:
            mark = hashlib.file_digest(f, "sha256").hexdigest()[:16]   # as tag(), without a video of 400 MB in memory
        kind, packed = mimetypes.guess_type(str(path))   # of table.tsv.gz: a table, packed with gzip
        mime = mime or (kind if not packed else None) or "application/octet-stream"
        routes[url] = dict(url=quote(url), path=str((LIVE_SITE / path.relative_to(SITE) if SITE in path.parents else path).relative_to(ROOT)),
                           mime=mime, tag=mark)
    return f"{quote(url)}?v={routes[url]['tag']}"


def write(url, body):
    path = SITE / (url.removeprefix("/wiki").strip("/") + ".html" if url != "/wiki/" else "index.html")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body, encoding="utf-8")
    publish(url, path, "text/html; charset=utf-8")


def ids():
    """YouTube id -> the player's address, for every video in the player."""
    out = {}
    for key, v in videos.items():
        if m := re.search(r"-([\w-]{11})\.\w+$", v["file"]):
            out[m[1]] = key
    return out


def outside(body):
    """Point outside links somewhere that works: our player, or an archived copy (see tools/links.py)."""
    def fix(m):
        u = html.unescape(m[1])
        if y := re.search(r"(?:youtube\.com/(?:watch\?(?:[^ ]*&)?v=|embed/|v/)|youtu\.be/)([\w-]{11})", u):
            if y[1] in ours:
                return f'<a href="/viewer#{ours[y[1]]}" title="Opens in our player"'
        known = links.get(u) or links.get(u.rstrip("/")) or {}
        if known.get("archive") not in (None, "?"):
            return f'<a class="archived" title="The original is gone. This opens a saved copy at the Internet Archive." rel="noreferrer" href="{esc(known["archive"])}"'
        if known.get("status") in ("gone", "no answer", "moved to home page"):
            return f'<a class="dead" title="{esc(known.get("why") or "The original is gone, and no copy was found")}" rel="noreferrer" href="{esc(u)}"'
        copy = f' data-copy="{esc(known["copy"])}"' if str(known.get("copy")).startswith("https://") else ""
        return f'<a rel="noreferrer"{copy} href="{esc(u)}"'
    body = re.sub(r'<a (?:rel="noreferrer" )?href="(https?://[^"]+)"', fix, body)
    # Behind a link that still works: a small sign (wiki.css) that leads to a saved copy. In the list of sources at the end the words stand in its place.
    body = re.sub(r'(<a rel="noreferrer") data-copy="[^"]+"( [^>]*>[^<]*</a>, <a [^>]*>archived copy</a>)', r"\1\2", body)   # a citation that names its copy already
    signed, lists = False, body.find('<details class="sources" id="sources">')
    def beside(m):
        nonlocal signed
        when = re.search(r"/web/(\d{4})(\d\d)(\d\d)", m[2])
        when = f" of {MONTHS[int(when[2]) - 1]} {int(when[3])}, {when[1]}" if when else ""
        if 0 <= lists < m.start():
            return f'{m[1]}{m[3]}, <a rel="noreferrer" href="{m[2]}">saved copy{when}</a>'
        signed = True
        return f'{m[1]}{m[3]}<a class="copy" title="Saved copy{when}, at the Internet Archive" rel="noreferrer" href="{m[2]}"></a>'
    body = re.sub(r'(<a rel="noreferrer") data-copy="([^"]+)"( [^>]*>.*?</a>)', beside, body, flags=re.S)
    if signed and (end := body.rfind("</article>")) > 0:
        body = f'{body[:end]}<p class="dim"><span class="copy"></span> behind a link leads to a saved copy of that page at the Internet Archive.</p>{body[end:]}'
    return body


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower().replace("*", "star")).strip("-")


@cache
def converted_before():
    """What md() made in the last build, from wiki/_code/markdown.json. Nothing if this program, Python or the Markdown package has changed since."""
    try:
        kept = json.loads((HERE / "_code/markdown.json").read_text())
    except (OSError, ValueError):
        return {}
    return kept["texts"] if kept["by"] == md_by() else {}


def md_by():
    return tag(PROGRAM + f"{sys.version} {markdown.__version__}".encode())


def plain(words):
    """Markdown, links and HTML as bare words, for the text of a picture and the like."""
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", inline(words)))).strip()


def shortened(body):
    """A table cell written "SHORT <!--more--> REST" shows the short form, and a press opens the rest."""
    return body if "<!--more-->" not in body else re.sub(r"(<td[^>]*>)((?:(?!</td>).)*?)\s*<!--more-->\s*(.*?)</td>", r'\1<details class="more"><summary>\2</summary>\3</details></td>', body, flags=re.S)


# Words in the commands of the test log that stand for something else: (pattern in the text of an entry, the word, its meaning). A log page explains those that it uses.
WORDS_OF_LOGS = (
    (r"\bWORK(?:DIR|FOLDER)?\b", "WORK, WORKDIR, WORKFOLDER", "a folder outside the project for temporary files, which the reader chooses. For the older tests `bash analysis/work-folder.sh WORK` fills it, and with `videos` at the end it adds the short videos (7 GB)"),
    (r"\b(?:EMPTYFOLDER|OUTDIR|SCRATCH|FOLDER)\b", "FOLDER, EMPTYFOLDER, OUTDIR, SCRATCH", "a folder that the reader chooses, for files that the program reads or writes"),
    (r"\bOUT(?:\.\w+)?\b", "OUT, OUT.tsv, OUT.png", "the file or folder that the program writes, under a name that the reader chooses"),
    (r"\b(?:PY|(?:CPU)?PYTHON)\b", "PY, PYTHON, CPUPYTHON", "Python 3 with the packages that the script names, mostly numpy, scipy, Pillow and matplotlib"),
    (r"\b(?:TORCH_?PYTHON|GPUPYTHON|PYTORCH|PY_TORCH|TORCH)\b", "TORCHPYTHON, GPUPYTHON, PYTORCH, TORCH", "Python 3 with the package PyTorch"),
    (r"\b(?:BLENDER_PYTHON|NEW_PYTHON|BPY)\b", "BLENDER_PYTHON, NEW_PYTHON, BPY", "Python 3 with `bpy`, the package of the 3D program Blender, version 4.2.23"),
    (r"\bPROJECT\b", "PROJECT", "the folder of this project"),
    (r"\bCOPY\b", "COPY", "a folder with a copy of `transcripts`, so that the original is not changed"),
    (r"`A`|\bA/\w", "A", "the folder `analysis/sources-study`"),
    (r"\bwp-golden\b", "wp-golden", "a folder with four pictures of the cover of the Golden Record. The folders of the picture searches are listed in `analysis/sources-study/image-lists/all-files.tsv`"),
    (r"\bNOISE\b", "NOISE", "the file `analysis/season15/inputs/noise.pkl`, the noises of season 15"),
    (r"(?i)\blists? `[a-z]", "list `name`", "the file `analysis/inputs/name.tsv`, which gives the input files of the test with size and fingerprint"),
    (r"(?i)\bshort videos\b", "short videos", "the list `short-videos`: 77,417 saved videos of the first channel, and the tables made from them"),
    (r"(?i)\bsaved again\b", "saved again", "the output of a second run, in `analysis/log-checks/outputs/`"),
)


def explained(body):
    """On a page of the test log: the words above, once at the top, and a link to them in each entry that uses one."""
    text = html.unescape(re.sub(r"</?code>", "`", body))
    used = [(w, m) for p, w, m in WORDS_OF_LOGS if re.search(p, text)]
    if not used:
        return body
    def link(entry):
        first = True
        def line(m):
            nonlocal first
            if not first or not any(re.search(p, html.unescape(re.sub(r"</?code>", "`", m[0]))) for p, *_ in WORDS_OF_LOGS):
                return m[0]
            first = False
            return f'{m[1]} <a class="dim" href="#abbreviations">(abbreviations)</a></li>'
        return re.sub(r"(<li><strong>(?:Inputs|Run|Raw results):</strong>(?:(?!</?li>).)*)</li>", line, entry, flags=re.S)
    body = "".join(map(link, re.split(r"(?=<h3[ >])", body)))
    rows = "".join(f"<li><b>{inline(w)}</b>: {inline(m)}</li>" for w, m in used)
    pane = ('<details class="data" id="abbreviations"><summary>Abbreviations in the commands and lists of files</summary>'
            f'<p>Commands run from the project folder. After <code>python3</code>, <code>-I</code> keeps settings of the computer out of the run, and <code>-B</code> writes no cache files.</p><ul>{rows}</ul>'
            '<p>Any other word in capitals stands for a file, a folder or a value that the reader supplies. Most scripts explain it in their first lines.</p></details>')
    return re.sub(r"(?=<h2[ >])", lambda m: pane, body, count=1)


def unlinked(text):
    """[[page|words]] as its words, and [[page]] as the page's name."""
    return re.sub(r"\[\[(?:[^]|]*\|)?([^]]*)\]\]", r"\1", text)


panes = {}   # mark -> HTML. Markdown would close the tags of a 3D pane early inside another block, so that a mark stands in its place until the text is converted


def md(text):
    """Markdown as (HTML, headings). Nobody may change the headings: the same text gives the same list again."""
    key = tag(text.encode("utf-8", "surrogatepass"))
    if key not in converted:
        converted[key] = converted_before().get(key) or convert(text)
    page, headings = converted[key]
    return (re.sub(r"<!--pane (\w+)-->", lambda m: panes[m[1]], page), headings) if panes and "<!--pane " in page else converted[key]


def keep_converted():
    """For the next build: only the texts of this one."""
    kept = HERE / "_code/markdown.json"
    used_code.add(kept.name)
    if converted.keys() != converted_before().keys():
        kept.parent.mkdir(exist_ok=True)
        new = kept.with_suffix(".new")
        new.write_text(json.dumps(dict(by=md_by(), texts=converted), separators=(",", ":")))
        new.replace(kept)


def convert(text):
    m = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "toc", "md_in_html"],
                          extension_configs={"toc": {"permalink": False, "toc_depth": "2-3"}})
    return re.sub(r"<table>\n<thead>.*?</table>", stacked, m.convert(text), flags=re.S), m.toc_tokens


def stacked(m):
    """A table of three or more columns: on a phone each row becomes a block, and each cell shows its column's heading (see wiki.css)."""
    heads = [html.unescape(re.sub(r"<[^>]+>", "", h)).strip() for h in re.findall(r"<th[^>]*>(.*?)</th>", m[0], re.S)]
    if len(heads) < 3:
        return m[0]
    if "<!--table-->" in m[0]:   # written in a heading: a table of short values, which stays a table on a phone
        return m[0].replace("<!--table-->", "").replace("<table>", '<table class="kept">', 1)
    place = iter(range(10 ** 6))
    def label(c):   # the first cell is the block's title. It needs its heading only when it is as short as "7a"
        i = next(place) % len(heads)
        return f'{c[1]} data-h="{esc(heads[i])}">{c[2]}</td>' if heads[i] and (i or len(c[2]) <= 3) else c[0]
    return re.sub(r"(<td[^>]*)>(.*?)</td>", label, m[0], flags=re.S).replace("<table>", '<table class="stack">', 1)


def entries(body):
    """A test log: every entry folded to its question and its answer. The headings keep their addresses, and wiki.js opens the entry that a link leads to."""
    def fold(part):
        m = re.match(r"(<h3.*?</h3>)\s*(?:<p>((?:<strong>Later result(?:(?!</p>).)*</p>\s*<p>)?.*?)</p>)?(.*)", part, re.S)   # a later result, and then the first answer
        return f'<details class="entry"><summary>{m[1]}<span>{re.sub(r"</p>\s*<p>", "<br>", m[2] or "")}</span></summary>{m[3]}</details>\n' if m else part
    return "".join(map(fold, re.split(r"(?=<h[23][ >])", body)))


def folded(body):
    """Every folded block gets an address, made from its heading, so that it can be linked to."""
    have = set(re.findall(r'\bid="([^"]+)"', body))
    def name(m):
        words = re.sub(r": [\d,]+ pairs in \d+ techniques$", "", html.unescape(re.sub(r"<[^>]+>", "", m[2])).strip())   # counts that change would change the address
        base = key = "fold-" + (slug(words)[:60].strip("-") or "block")
        n = 1
        while key in have:
            n += 1
            key = f"{base}-{n}"
        have.add(key)
        return f'<details class="{m[1]}" id="{key}">{m[3]}'
    return re.sub(r'<details class="(data[^"]*)">(?=\s*<summary>(.*?)</summary>)()', name, body, flags=re.S)


def certain(body):
    """In a column called Certainty, the words of the scale stand out and say their definition, and the heading leads to the scale."""
    scale = {w: re.sub(r"[*`]", "", unlinked(d)) for w, d in re.findall(r"^\| \*\*(Proven|Very likely|Likely|Possible|Unknown)\*\* \| (.+?) \|$", pages["how-this-project-works"]["body"], re.M)}
    def table(m):
        heads = re.findall(r"<th[^>]*>(.*?)</th>", m[0], re.S)
        if "Certainty" not in heads:
            return m[0]
        at = heads.index("Certainty")
        mark = lambda t: re.sub(r"<[^>]*>|(?<!\bnot )\b(proven|very likely|likely|possible|unknown)\b", lambda w: f'<b class="sure" title="{esc(scale.get(w[1].capitalize(), ""))}">{w[1]}</b>' if w[1] else w[0], t, flags=re.I)
        def row(r):
            place = iter(range(10 ** 6))
            return re.sub(r"(<td[^>]*>)(.*?)</td>", lambda c: c[1] + mark(c[2]) + "</td>" if next(place) == at else c[0], r[0], flags=re.S)
        out = re.sub(r"<tr>.*?</tr>", row, m[0], flags=re.S)
        return re.sub(r"(<th[^>]*>)Certainty</th>", r'\1<a href="/wiki/how-this-project-works#degrees-of-certainty" title="What the words of certainty mean">Certainty</a></th>', out, count=1)
    return re.sub(r"<table.*?</table>", table, body, flags=re.S)


def check_tables(text, where):
    """Markdown silently drops the cells of a row that has more than its heading. Report them."""
    cells = lambda l: re.sub(r"`[^`]*`|\\\|", "", l).strip().removeprefix("|").removesuffix("|").count("|") + 1
    wide = 0
    for before, line in zip([""] + text.split("\n"), text.split("\n")):
        if re.fullmatch(r"\s*\|?(\s*:?-+:?\s*\|)+(\s*:?-+:?\s*)?", line) and "|" in before:
            wide = cells(before)
        elif "|" not in line:
            wide = 0
        elif wide and cells(line) > wide:
            problems.append(f"{where}: a table row has {cells(line)} cells under {wide} headings, so the last won't show: {line.strip()[:70]}")


# ---- pages ----------------------------------------------------------------
def load():
    pages = {}
    for folder, *_ in SECTIONS:
        for f in sorted((HERE / "pages" / folder).glob("*.md")):
            text = checks.fill(f.read_text(encoding="utf-8").replace("{repository}", public_folder()).replace("{corrections}", corrections()), f.name, problems)
            checks.folds(text, f.name, problems)
            for block in re.findall(r"^```[^\n]*\n(.*?)^```", text, re.M | re.S):   # commands are there to be copied: no numbers and no prompts before them
                if bad := re.search(r"^[ \t]*(?:\d+[.)]?|\$|>)[ \t]+(?:python3?|node|sh|cd|mkdir|cp|git|curl|ffmpeg|yt-dlp|7z|pip)[ \t].*", block, re.M):
                    problems.append(f"{f.name}: a command with a number or a prompt before it: {bad[0].strip()[:60]}")
            _, head, body = text.split("---\n", 2)
            meta = yaml.safe_load(head)
            home, folder = folder, meta.get("section") or folder   # "section:" puts a page in the menu of another section, without moving its file
            if folder not in [s for s, *_ in SECTIONS]:
                problems.append(f"{f.name}: section is one of {', '.join(s for s, *_ in SECTIONS)}")
                folder = home
            for k in ("title", "summary"):
                if not meta.get(k):
                    problems.append(f"{f.name}: no {k}")
            if f.stem in pages:
                problems.append(f"{f.name}: two pages share this name")
            meta["date"] = str(meta["date"]) if meta.get("date") else None
            if meta.get("until") and not (meta["date"] and str(meta["until"]) > meta["date"]):
                problems.append(f"{f.name}: until is the day of the last video, later than date")
            if isinstance(meta.get("length"), int):
                problems.append(f"{f.name}: put quotes around the length, or YAML reads it as a number")
            if meta.get("state") not in (None, *STATES):
                problems.append(f"{f.name}: state is one of {', '.join(STATES)}")
            if (meta.get("state") is None) != (meta.get("group") is None):
                problems.append(f"{f.name}: state and group go together")
            meta["tags"] = [OLD_TAGS.get(t, t) for t in meta.get("tags") or []]
            if not isinstance(meta["tags"], list) or len(set(meta["tags"])) < len(meta["tags"]):
                problems.append(f"{f.name}: tags is a list in [ ], each tag once")
            for t in meta["tags"]:
                if t not in sum(TAGS.values(), ()):
                    problems.append(f'{f.name}: "{t}" is not one of the tags in STYLE.md')
            if meta.get("family") and meta["family"] not in FAMILIES.get(folder, ()):
                problems.append(f'{f.name}: "{meta["family"]}" is not a group of {folder}. They are: {", ".join(FAMILIES.get(folder, ())) or "none"}')
            if folder in FAMILIES and not meta.get("family") and meta.get("order", 50) > 1:
                problems.append(f"{f.name}: no family. The groups of {folder} are: {', '.join(FAMILIES[folder])}")
            meta["families"] = meta.get("families") or []
            if not isinstance(meta["families"], list):
                problems.append(f"{f.name}: families is a list in [ ]")
                meta["families"] = []
            unknown = [k for k in meta["families"] if not (HERE / "pages/families" / f"{k}.md").is_file()]
            for k in unknown:
                problems.append(f'{f.name}: "{k}" is not a page in pages/families')
            meta["families"] = [k for k in meta["families"] if k not in unknown]
            meta["also"] = meta.get("also") or {}   # further sections whose menu shows the page too -> its group there, or nothing
            if not isinstance(meta["also"], dict):
                problems.append(f'{f.name}: also is written {{section: group}}, or {{section: }} where the section has no groups')
                meta["also"] = {}
            for s, g in meta["also"].items():
                if s not in [s for s, *_ in SECTIONS] or s == "families" or s == folder and g == meta.get("family"):
                    problems.append(f"{f.name}: also names other sections, or another group of the page's own, and not families, which has its own line")
                elif g not in FAMILIES.get(s, (None,)):
                    problems.append(f"{f.name}: also: {s} needs one of its groups: {', '.join(FAMILIES[s]) if s in FAMILIES else 'none'}")
            meta["was"] = [str(w) for w in (meta["was"] if isinstance(meta.get("was"), list) else [meta["was"]] if meta.get("was") else [])]
            pages[f.stem] = meta | dict(slug=f.stem, folder=folder, body=body, file=f)
            folder = home
    return pages


def moves():
    """Old page names -> the page that took each over, from the "was:" lines."""
    out = {}
    for p in pages.values():
        for w in p["was"]:
            if not re.fullmatch(r"[a-z0-9-]+", w):
                problems.append(f'{p["file"].name}: "was: {w}" is not a page name')
            elif w in pages:
                problems.append(f'{p["file"].name}: says it was {w}, but {pages[w]["file"].name} still exists. Until that is deleted, links go to the old page')
            elif w in out:
                problems.append(f'{p["file"].name} and {out[w]}.md both say they were {w}')
            else:
                out[w] = p["slug"]
    return out


def page_called(name):
    name = name.partition("#")[0].strip()
    return pages.get(name) or pages.get(moved.get(name))


def mentions():
    """For each page, the pages whose text links to it. Long lists of links, such as the timeline, don't count."""
    out = {}
    for p in pages.values():
        to = {q["slug"] for m in re.findall(r"\[\[([^]|]+)", p["body"]) if (q := page_called(m))} - {p["slug"]}
        p["links"] = to
        if len(to) <= 25 and p["slug"] not in ("tried", "failed-attempts") and not p["slug"].startswith(("test-log", "findings", "ledger")):
            for t in to:
                out.setdefault(t, []).append(p)
    return out


def coloured(text, lexer):
    """The text as colored HTML. It is kept in wiki/_code/ under the fingerprint of all that decides it, because coloring takes long."""
    kept = HERE / "_code" / f"{tag(f'{pygments.__version__} {type(lexer).__name__} {text}'.encode('utf-8', 'surrogatepass'))}.html"
    used_code.add(kept.name)
    if kept.exists():
        return kept.read_bytes().decode("utf-8")
    out = highlight(text, lexer, HtmlFormatter(cssclass="code"))
    kept.parent.mkdir(exist_ok=True)
    new = kept.with_suffix(f".{os.getpid()}")   # so that a killed build leaves no half file, and two programs at once don't share one
    new.write_bytes(out.encode("utf-8"))
    new.replace(kept)
    return out


HOME = str(Path.home())
if HOME in ("/", "/root"):   # in a container. It names nobody, and one-offs/root is a video
    HOME = "(no home folder)"


def hide_home(text):
    """Paths of the home folder begin with ~, so that nobody's name is shown."""
    return text.replace(HOME, "~")


def assets(name, folder=HERE / "assets"):
    """The style and the script of one kind of page or box: the line that loads each."""
    css, js = (publish(f"/wiki/assets/{name}.{x}", folder / f"{name}.{x}") for x in ("css", "js"))
    return f'<link rel="stylesheet" href="{css}">', f'<script src="{js}" defer></script>'


def publish_text(rel):
    """A text file, opened as plain text. One that names the home folder is published as a copy without it."""
    p, url = ROOT / rel, "/wiki/raw/" + rel
    if url not in routes and HOME.encode() in (raw := p.read_bytes()):
        p = SITE / "plain" / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(raw.replace(HOME.encode(), b"~"))
    return publish(url, p, "text/plain; charset=utf-8")


def evidence(rel, label=None):
    """Link to a script or output file, shown as a readable page."""
    p = ROOT / rel
    if p.is_dir():   # a whole folder: the file list, showing only that folder
        return f'<a href="/wiki/files#{quote(rel.rstrip("/"))}/">{label or f"<code>{esc(rel)}</code>"}</a>'
    if not p.is_file():
        problems.append(f"missing evidence file {rel}")
        return f"<code>{esc(rel)}</code>"
    label = label or f"<code>{esc(p.name)}</code>"
    if p.suffix not in CODE:
        return f'<a href="{publish("/wiki/file/" + rel, p)}">{label}</a>'
    url = "/wiki/code/" + rel
    if url not in done:
        done.add(url)
        raw = publish_text(rel)
        text = hide_home(p.read_text(encoding="utf-8", errors="replace"))
        lines, table = len(text.splitlines()), p.suffix in (".csv", ".tsv")
        if table:
            rows = [r for _, r in zip(range(501), csv.reader(io.StringIO(text), delimiter="\t" if p.suffix == ".tsv" else ","))]
            wide = max(map(len, rows), default=0)
            cells = lambda r, k: "<tr>" + "".join(f"<{k}>{esc(c[:300])}</{k}>" for c in r + [""] * (wide - len(r))) + "</tr>"
            cut = lines > len(rows)
            shown = f'<div class="grid" tabindex="0" role="region" aria-label="{esc(p.name)}"><table><thead>{cells(rows[0], "th")}</thead><tbody>{"".join(cells(r, "td") for r in rows[1:])}</tbody></table></div>' if rows else "<p>The file is empty.</p>"
            size_ = f'{lines - 1:,} rows. {f"The first {len(rows) - 1} are shown. " if cut else ""}' if rows else ""
        else:
            cut = len(text) > 300_000
            try:
                lexer = get_lexer_for_filename(p.name) if p.suffix not in {".txt", ".log"} else TextLexer()
            except ClassNotFound:
                lexer = TextLexer()
            prose = p.suffix in {".txt", ".log", ".md"}
            laid_out = 2 * sum(len(l) > 120 and " " * 20 in l for l in text[:300_000].splitlines()) > lines   # columns made with blanks, as in a page of text: broken lines would spoil them
            size_ = f'{lines:,} line{"s" * (lines != 1)}. {"Only the start is shown. " if cut else ""}'
            shown = f'<label class="wrap"><input type="checkbox" id="wrap"{" checked" if prose and not laid_out else ""}> Break long lines</label>' + coloured(text[:300_000], lexer)
        users = "".join(f'<li><a href="/wiki/{s}">{esc(t)}</a></li>' for s, t in dict.fromkeys(cited.get(rel, [])))
        ran = "".join(f'<li><a href="{u}">{esc(t)}</a></li>' for u, t in tested.get(rel, []))
        if ran and ran.count("<li>") > 6:
            ran = f'<details class="data"><summary>{ran.count("<li>")} tests</summary><ul>{ran}</ul></details>'
        elif ran:
            ran = f"<ul>{ran}</ul>"
        what = about(p); what += "." if what and what[-1] not in "…?" else ""
        folder = str(Path(rel).parent)
        write(url, frame(p.name, f'<p class="crumb"><a href="/wiki/files">All project files</a> › <a href="/wiki/files#{quote(folder)}/">{esc(folder)}/</a></p><h1>{esc(p.name)}</h1>{f"<p>{esc(what)}</p>" if what else ""}'
                         f'<p class="dim">{size_}<a href="{raw}">Open the plain file</a> · <a href="{raw}" download="{esc(p.name)}">Download</a> ({size(p.stat().st_size)})</p>'
                         + (f"<h2>Pages that use it</h2><ul>{users}</ul>" if users else "") + (f"<h2>Tests that name it</h2>{ran}" if ran else "")
                         + ("<h2>The file</h2>" if users or ran else "") + shown, wide=True, said=what))
    return f'<a href="{quote(url)}">{label}</a>'


def file_links(body, name):
    """Links written by hand to a project file ([words](/wiki/file/analysis/...)): the file is published, or reported as missing."""
    def fix(m):
        rel = unquote(html.unescape(m[1]))
        if not (ROOT / rel).is_file():
            problems.append(f"{name}: link to missing file {rel}")
            return m[0]
        return f'<a href="{re.search(chr(34) + "([^" + chr(34) + "]+)" + chr(34), evidence(rel, "x"))[1]}"'
    return re.sub(r'<a href="/(?:wiki/file|wiki/code|files)/((?:analysis|checks|findings|sources|tools|transcripts|viewer|wiki)/[^"#?]+)"', fix, body)


def size(n):
    return f"{n / 1e6:.1f} MB" if n >= 1e6 else f"{max(1, round(n / 1000))} KB"


def data(rel, caption=""):
    """A table or text file in a pane that opens on the page, with a link to the whole file."""
    p = ROOT / rel
    if not p.is_file():
        problems.append(f"missing data file {rel}")
        return ""
    text = hide_home(p.read_text(encoding="utf-8", errors="replace"))
    lines = text.count("\n")
    link = f'<a href="{publish_text(rel)}" download="{esc(p.name)}">Download {esc(p.name)}</a> ({size(p.stat().st_size)})'
    if p.suffix in (".csv", ".tsv"):
        rows = [r for _, r in zip(range(41), csv.reader(io.StringIO(text), delimiter="\t" if p.suffix == ".tsv" else ","))]
        cell = lambda t, k: f"<{k}>{esc(t[:80])}</{k}>"
        shown = "<table><thead><tr>" + "".join(cell(c, "th") for c in rows[0]) + "</tr></thead><tbody>" + "".join("<tr>" + "".join(cell(c, "td") for c in r) + "</tr>" for r in rows[1:]) + "</tbody></table>" if rows else "<p>The file is empty.</p>"
        more = f"The first {len(rows) - 1} of {lines - 1:,} rows. " if lines > 41 else ""
    else:
        shown, more = f"<pre>{esc(text[:6000])}</pre>", "The start of the file. " if len(text) > 6000 else ""
    return f'<details class="data"><summary>{inline(caption) if caption else esc(p.name)}</summary><p class="dim">{more}{link}</p>{shown}</details>'


def about(p):
    """What a script does: the first sentence of its opening comment, which may go over several lines."""
    if p.suffix not in (".py", ".c", ".sh", ".mjs"):
        return ""
    text = re.sub(r"^#!.*\n", "", hide_home(p.read_text(encoding="utf-8", errors="replace")[:6000])).lstrip()
    if m := p.suffix == ".py" and re.match(r'(?:#.*\n|\s)*(?:"""|\'\'\')\s*(.+?)(?:"""|\'\'\'|$)', text, re.S) or re.match(r"/\*+\s*(.+?)\*/", text, re.S):
        lines = m[1].split("\n")
    else:
        sign = "#" if p.suffix in (".py", ".sh") else "//"
        lines = [l.removeprefix(sign).removeprefix(" ") for l in itertools.takewhile(lambda l: l.startswith(sign), text.split("\n"))]
    lines = [l.removeprefix(" * ") for l in lines[:1] + list(itertools.takewhile(lambda l: l.strip() and not re.match(r" (?!\* )", l), lines[1:]))]   # an empty or indented line ends it: a list or a command follows
    said = re.split(r"(?<=[.?]) ", re.sub(r"\s+", " ", " ".join(lines)).strip())[0].strip(" */.:")   # a colon does not end it, or "BREADTH: what its red levels hold" would say only BREADTH
    said = american.convert(said, lambda *_: None, own=True)   # in what is shown only: the programs keep their words, since citations give their checksums
    return said if len(said) <= 240 else said[:240].rsplit(" ", 1)[0] + " …"


def files():
    """Every file of the project that is kept in git, by folder. Text opens as plain text, never as a page."""
    listed = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, text=True)
    if listed.returncode:
        sys.exit(f"The wiki needs a copy made with git clone: git cannot list the files. It says: {listed.stderr.strip()}")
    names = listed.stdout.split("\0")
    folders = {}
    for n in names:
        p = ROOT / n
        if n and p.is_file() and not n.startswith(("sources/community-wiki/", "wiki/pages/")) and "/." not in "/" + n:
            top = n.split("/")
            folders.setdefault("/".join(top[:min(len(top) - 1, 3)]) or "(top)", []).append(p)
    out = []
    for name, ps in sorted(folders.items()):
        rows = []
        for p in sorted(ps):
            rel = str(p.relative_to(ROOT))
            kind = mimetypes.guess_type(p.name)[0] or ""
            media = kind.startswith(("image/", "audio/", "video/")) and "svg" not in kind
            binary = not media and p.suffix not in CODE | {".js", ".css", ".service", ".mod", ".yaml", ".md", ""}
            code = "/wiki/code/" + rel
            url = quote(code) if code in done else publish("/wiki/file/" + rel, p, "application/octet-stream" if binary else None) if media or binary else publish_text(rel)
            note = about(p)
            rows.append(f'<li><a href="{url}">{esc(rel[len(name) + 1:] if name != "(top)" else rel)}</a> <small>{size(p.stat().st_size)}</small>{f"<span>{esc(note)}</span>" if note else ""}</li>')
        out.append(f'<details class="folder"><summary>{esc(name)}/ <small>{len(ps)} file{"s" * (len(ps) > 1)}</small></summary><ul>{"".join(rows)}</ul></details>')
    return f'<p><input type="search" id="find" placeholder="A file name, a folder, or a word of its description" aria-label="Find a file"></p><p class="dim" id="found" role="status"></p><div id="files">{"".join(out)}</div>'


def tests():
    """Test log entries, for linking from the pages they are about: (address, title, text)."""
    out = []
    for p in pages.values():
        if p["slug"].startswith("test-log"):
            _, toc = md(wikilinks(p["body"], p["slug"]))   # no widgets: they would publish pages before the search index exists
            flat = [t for top in toc for t in [top, *top["children"]]]
            parts = re.split(r"^#{2,3} +(.+)$", p["body"], flags=re.M)
            for i in range(1, len(parts), 2):
                name = html.unescape(re.sub(r"[*`]| *<span[^>]*></span>", "", unlinked(parts[i]))).strip()
                if "**Inputs" in parts[i + 1] and (t := next((t for t in flat if html.unescape(t["name"]) == name), None)):
                    out.append((f'/wiki/{p["slug"]}#{t["id"]}', name, parts[i] + parts[i + 1]))
    return out


lengths = None   # address of a sound -> its seconds, kept in _thumbs/lengths.json


def seconds(url, p):
    """The length of a sound, so that a page can show it without loading the sound; None if it cannot be measured here."""
    global lengths
    kept = HERE / "_thumbs/lengths.json"
    if lengths is None:
        lengths = json.loads(kept.read_text()) if kept.exists() else {}
    if url not in lengths:
        try:
            lengths[url] = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True, check=True).stdout)
        except (OSError, subprocess.CalledProcessError, ValueError):
            return None
        kept.parent.mkdir(exist_ok=True); new = kept.with_suffix(f".{os.getpid()}"); new.write_text(json.dumps(lengths)); new.replace(kept)
    return lengths[url]


def sound(ref, caption=""):
    """A short sound to play on the page."""
    p = ROOT / ref
    if not p.is_file():
        problems.append(f"missing sound {ref}")
        return ""
    cap = inline(caption or p.stem); url = publish("/wiki/file/" + ref, p); long = seconds(url, p)
    return (f'<figure class="sound"><figcaption>{cap}</figcaption><audio controls {f'preload="none" data-long="{long:.3f}"' if long else 'preload="metadata"'} aria-label="{esc(html.unescape(re.sub("<[^>]+>", "", cap)))}" src="{url}"></audio>'
            f'<a class="dim" href="/wiki/sound-viewer#file/{esc(quote(ref))}">Open in the sound viewer</a></figure>')


def lossless(p):
    """The same pixels in a smaller file, made once. None if that saves less than a tenth."""
    small = HERE / "_thumbs" / f"same-{tag(str(p.relative_to(ROOT)).encode() + p.read_bytes())}.webp"
    if not small.exists():
        from PIL import Image
        im = Image.open(p); buf = io.BytesIO()
        if im.mode in ("1", "L", "LA", "P", "RGB", "RGBA") and not {"icc_profile", "gamma", "chromaticity"} & set(im.info) and getattr(im, "n_frames", 1) == 1:   # anything unusual stays as it is
            im.convert("RGBA" if "A" in im.mode or "transparency" in im.info else "RGB").save(buf, "webp", lossless=True, exact=True, quality=90, method=4)
        new = small.with_suffix(f".{os.getpid()}")   # never half a file, if the build is stopped
        new.write_bytes(buf.getvalue() if buf.tell() < .9 * p.stat().st_size else b""); new.replace(small)
    return small if small.stat().st_size else None


def single_pictures(p, ref, caption):
    """A picture joined from several, shown as separate pictures under one caption, each with an address of its own. "" for any other. parts.py finds the cuts."""
    if p.suffix.lower() not in (".png", ".jpg", ".jpeg", ".webp"): return ""
    folder = HERE / "_thumbs"; folder.mkdir(exist_ok=True)
    found = folder / f"parts-{tag(p.read_bytes() + repr((parts.named(caption), parts.HAND.get(ref), parts.VERSION)).encode())}.json"
    if not found.exists():
        new = found.with_suffix(f".{os.getpid()}"); new.write_text(json.dumps(parts.parts(p, ref, caption))); new.replace(found)
    several = json.loads(found.read_text())
    if not several: return ""
    from PIL import Image
    across = several[-1][0] == "right"; whole = Image.open(p).convert("RGB"); out = []
    long = sum(b[2] - b[0] for _, b in several) if across else max(b[2] - b[0] for _, b in several)
    name = "-".join(p.relative_to(ROOT).with_suffix("").parts[-2:]).replace(" ", "_")
    for place, box in several:
        one = folder / f"{name}-{place}.png"; made = whole.crop(box); buf = io.BytesIO(); made.save(buf, "png", optimize=True)
        if not one.exists() or one.read_bytes() != buf.getvalue():
            new = one.with_suffix(f".{os.getpid()}"); new.write_bytes(buf.getvalue()); new.replace(one)
        full = publish("/wiki/picture/" + one.name, one); small = lossless(one) if one.stat().st_size > 8000 else None
        w, h = made.size
        out.append(f'<a href="{full}" data-place="{esc(place.capitalize())}" style="--part:{w / long:.4f}"><img src="{publish("/wiki/thumb/" + small.name, small) if small else full}" alt="{esc(place.capitalize() + ": " + plain(caption))}" width="{w}" height="{h}" style="--w:{w};--r:{w / h:.4f}" loading="lazy"></a>')
    return f'<figure><div class="parts{"" if across else " down"}" style="--long:{long}">{"".join(out)}</div><figcaption>{inline(caption)}</figcaption></figure>'


def image(ref, caption="", alt=None):
    caption, _, solid = caption.partition("| 3D: ")   # "::image PICTURE | caption | 3D: models/x@0,0" adds a button that puts the turnable thing in the picture's place
    caption = caption.strip()
    p = next((c for c in (ROOT / ref, DOCS / ref) if c.is_file()), None)
    if not p:
        problems.append(f"missing image {ref}")
        return ""
    if caption and not solid and (several := single_pictures(p, ref, caption)):
        return several
    # Big originals are linked, with a smaller copy on the page.
    full = publish("/wiki/file/" + str(p.relative_to(ROOT)), p)
    show = full
    if p.stat().st_size > 400_000 and p.suffix.lower() in (".png", ".jpg", ".jpeg"):
        from PIL import Image
        Image.MAX_IMAGE_PIXELS = None
        small = HERE / "_thumbs" / f"{tag(str(p.relative_to(ROOT)).encode())}.webp"
        if not small.exists() or small.stat().st_mtime < p.stat().st_mtime:
            small.parent.mkdir(exist_ok=True)
            im = Image.open(p).convert("RGB")
            im.thumbnail((1400, 1400))
            new = small.with_suffix(f".{os.getpid()}"); im.save(new, "webp", quality=86); new.replace(small)
        show = publish("/wiki/thumb/" + small.name, small)
    elif p.suffix.lower() == ".png" and p.stat().st_size > 8000 and (small := lossless(p)):
        show = publish("/wiki/thumb/" + small.name, small)
    moving = False
    try:
        from PIL import Image
        Image.MAX_IMAGE_PIXELS = None
        im = Image.open(p); w, h = im.size
        if moving := getattr(im, "n_frames", 1) > 1:   # it stands still on the page, and moves when it is pressed
            first = HERE / "_thumbs" / f"first-{tag(p.read_bytes())}.webp"
            if not first.exists():
                first.parent.mkdir(exist_ok=True); im.convert("RGB").save(first, "webp", lossless=True)
            show = publish("/wiki/thumb/" + first.name, first)
        shown = min(w, 1400 if p.stat().st_size <= 400_000 else round(w * min(1, 1400 / max(w, h))))   # reserve the space, so the page doesn't jump as pictures arrive
        dims = f' width="{w}" height="{h}" style="--w:{shown};--r:{w / h:.4f}"'
    except OSError:
        dims = ""
    alt = alt or plain(caption) or p.stem.replace("_", " ")
    if moving:
        caption += (". " if caption else "") + "The picture moves when it is pressed"
    cap = f"<figcaption>{inline(caption)}</figcaption>" if caption else ""
    return f'<figure><a href="{full}"><img src="{show}" alt="{esc(alt)}"{dims} loading="lazy"></a>{opens(solid) if solid else ""}{cap}</figure>'


def inline(s):
    return re.sub(r"^<p>|</p>$", "", md(wikilinks(s))[0])


def wikilinks(text, here=""):
    def link(m):
        target, _, label = m[1].partition("|")
        name, _, anchor = target.partition("#")
        page = page_called(name)
        if not page:
            problems.append(f"{here or '?'}: link to unknown page [[{name}]]")
            return label or name
        return f'<a href="/wiki/{page["slug"]}{"#" + anchor if anchor else ""}">{label or page["title"]}</a>'
    return re.sub(r"\[\[([^\]]+)\]\]", link, text)


def clock(n):
    n = int(n)   # cut off, as in the player
    return f"{int(n // 3600)}:{int(n % 3600 // 60):02}:{int(n % 60):02}" if n >= 3600 else f"{int(n // 60)}:{int(n % 60):02}"


def series_of(key):
    """The series a player video belongs to, named after its wiki page, or None."""
    v = videos[key]
    if v["coll"] in ("brother", "belt", "brine"):
        return "sn-brother" if v["coll"] == "brother" else v["coll"]
    if v["coll"] == "series":
        return "numbered-second-channel" if v["group"] == "Numbered" else v["group"].lower()
    m = re.fullmatch(r"(azo|form|or)-\d+", v["slug"])
    return m and m[1]


def missing(numbers):
    """Gaps in a run of numbers, when it is a run at all."""
    gaps = sorted(set(range(min(numbers), max(numbers) + 1)) - set(numbers)) if max(numbers) - min(numbers) < 3 * len(numbers) else []
    return gaps if len(gaps) < 30 else []


def spoken_list(xs):
    xs = [str(x) for x in xs]
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def series_file(name, data):
    path = SITE / "series" / f"{name}.json"
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    return publish(f"/wiki/series/{name}.json", path, "application/json")


def sheet_of(name, part, version, files):
    """A sheet of small pictures for a list of short clips, and each clip's length. The pictures come from tools/clip_thumbs.py."""
    global small
    folder = HERE / "_thumbs"; pic = folder / f"list-{name}{f'-{part}' if part != '' else ''}-{version}.webp"; facts = pic.with_suffix(".json")
    if not (pic.exists() and facts.exists()):
        if small is None:
            import numpy as np
            keep = folder / "clips.npz"
            small = {}
            if keep.exists():
                z = np.load(keep)
                small = {n: (p, float(t)) for n, p, t in zip(z["name"].tolist(), z["picture"], z["seconds"])}
        found = [small.get(str(f.relative_to(ROOT))) for _, f in files]
        if not all(found):
            unseen.update(str(f.relative_to(ROOT)) for (_, f), x in zip(files, found) if not x)
            return {}
        import numpy as np
        from PIL import Image
        N = 25; cols = min(200, math.ceil(len(found) ** .5)); rows = math.ceil(len(found) / cols); sheet = np.zeros((rows * N, cols * N, 3), np.uint8)
        for i, (p, _) in enumerate(found):
            y, x = i // cols * N, i % cols * N; sheet[y:y + N, x:x + N] = p
        Image.fromarray(sheet).save(pic, quality=82, method=4)
        times = [clock(round(t)) for _, t in found]
        facts.write_text(json.dumps(dict(c=cols, r=rows, d=times[0] if len(set(times)) == 1 else times)))
    f = json.loads(facts.read_text())
    return dict(sheet=[publish(f"/wiki/thumb/{pic.name}", pic, "image/webp"), f["c"], f["r"]], d=f["d"])


@cache
def flashing():
    """Video or series of short clips -> whether its picture flashes: a quarter of it changes color more than three times in a second (viewer/flashes.py)."""
    f = ROOT / "viewer/flashes.tsv"
    return {r[0]: max(int(n or 0) for n in r[2:4]) > 3 for r in csv.reader(f.read_text().splitlines()[1:], delimiter="\t")} if f.exists() else {}


def flashes(key, listed=None):
    """Whether this one flashes. One that was not measured, or whose mark is missing in the player's list, would play without a warning, so both are problems. listed: what that list says."""
    said = flashing().get(key)
    if said is None or listed is not None and said != listed:
        problems.append(f"{key}: " + ("viewer/flashes.tsv does not say whether it flashes" if said is None else "viewer/flashes.tsv and viewer/web/manifest.json differ on whether it flashes") + ". Run nice python3 viewer/flashes.py, then build again")
    return bool(said or listed)


def clips(name, part, title, files, said):
    """Publish one part of a series of short clips. files: [(number, path)] in order; said: what each one says. Returns the list's address, and a function that gives the clip numbered start or else the first."""
    root = len(f"{ROOT}/")   # all these files are below it, and relative_to() takes long for 120,000 of them
    version = tag("".join(f"{n}:{f.name};" for n, f in files).encode() + str(sum(f.stat().st_size for _, f in files)).encode())
    ext = ".webm" if files[0][1].suffix == ".webm" else ".mp4"
    base = f"/wiki/clip/{name}/{part}/" if part != "" else f"/wiki/clip/{name}/"
    for i, (n, f) in enumerate(files):
        url = f"{base}{n if part == "" else i}{ext}"
        routes[url] = dict(url=url, path=str(f)[root:], mime={".m4a": "audio/mp4", ".webm": "video/webm"}.get(f.suffix, "video/mp4"), tag=version)
    # One sign for each clip: the character it says, or a small letter for anything else, explained in "kinds".
    kinds = sorted({t for t in said if len(t) > 1})
    out = dict(title=title, base=base, end=f"{ext}?v={version}", n=[n for n, _ in files], say="".join(t if len(t) == 1 else chr(97 + kinds.index(t)) if t else " " for t in said), kinds=[sounds(k) for k in kinds])
    out |= sheet_of(name, part, version, files)
    if flash := flashes(f"clips/{name}/{part}".rstrip("/")):
        out["f"] = 1
    if part != "":
        out["counted"] = 1   # the address is the place in the list, because numbers repeat
    def pick(start):
        at = next((i for i, (n, _) in enumerate(files) if n == start), 0)
        n, t = files[at][0], said[at]
        return dict(d=out["d"][at] if isinstance(out.get("d"), list) else out.get("d", ""), at=at, part=0, number=n, file=files[at][1], title=f"{title}{'' if title == '♐' else ' '}{n}", src=f"{base}{n if part == "" else at}{ext}?v={version}", mime=f"video/{ext[1:]}", flash=flash, say=f"the voice says {t}" if len(t) == 1 else sounds(t))
    return series_file(f"{name}-{part}" if part != "" else name, out), pick



def sounds(t):
    """The transcripts' note for a clip that isn't one character, in words."""
    return "" if not t else "the voice says A, B, C" if t == "ABC" else "the voice reads A to Z, then 0 to 9" if t.startswith("ABCDEF") else t


def found_clips(folder):
    """YouTube id -> file, with the .mp4 preferred."""
    out = {}
    for f in sorted((ROOT / folder).iterdir(), key=lambda f: f.suffix == ".mp4") if (ROOT / folder).is_dir() else []:
        if f.suffix in (".mp4", ".m4a", ".webm"):
            out[re.sub(r"(\.f\d+)?\.\w+$", "", f.name)[-11:]] = f
    return out


def first_channel(name, start=None):
    """The parts of the two giant series: [(name shown, list address, clips, first number, last number)], and the clip to begin with."""
    parts, picks = giant(name)
    first = None
    for i, pick in enumerate(picks):
        one = pick(start)
        if not first or one["number"] == start != first["number"]:
            first = one | dict(part=i)
    return parts, first


@cache   # the lists are the same on every page; only the clip to begin with differs
def giant(name):
    """Publishes the lists of a giant series. Returns its parts, and for each part the function that picks a clip from it."""
    with open(ROOT / "analysis/videos.csv", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["series"] == ("brill" if name == "brill" else "unnamed")]
    have = found_clips(FIRST_CLIPS + ("brill" if name == "brill" else "original"))
    rows = [r for r in rows if r["youtube_id"] in have]
    if not rows:
        problems.append(f"no clips for {name}: run tools/unpack_clips.sh")
        return [], []
    groups = {}
    for r in rows:
        k = int(r["number"]) // 5000 if name == "brill" else int(r["season"])
        groups.setdefault(k, []).append((int(r["number"]), have[r["youtube_id"]], r["char"]))
    if name == "brill":
        if "nTceMc5r1Jw" in have:
            groups["37067"] = [(37067, have["nTceMc5r1Jw"], "8")]
        later = found_clips("archive-org/unfavorablesemicircle_201912/youtube2")
        with open(ROOT / "transcripts/brill-second-channel.csv", encoding="utf-8") as f:
            groups["50000"] = [(int(r["title"].split()[1]), later[r["youtube_id"]], r["transcript"]) for r in csv.DictReader(f) if r["youtube_id"] in later]
    parts, picks = [], []
    for k, g in groups.items():
        url, pick = clips(name, k, "♐BRILL" if name == "brill" else "♐", [(n, f) for n, f, _ in g], [t for *_, t in g])
        picks.append(pick)
        lo, hi = g[0][0], g[-1][0]
        label = f"Season {k}" if name != "brill" else "37067, a later one" if k == "37067" else f"{lo:,} to {hi:,}"
        parts.append((label, url, len(g), lo, hi))
    return parts, picks


def cut(keys):
    """The covers of these player videos, cut from the player's sheet of all of them, pixel for pixel: (address, columns, rows)."""
    thumbs, c = [videos[k]["thumb"] for k in keys], manifest["cols"]
    cols = math.ceil(len(thumbs) ** .5); rows = math.ceil(len(thumbs) / cols)
    pic = HERE / "_thumbs" / f"cut-{tag((manifest['sprite'] + str(thumbs)).encode())}.webp"
    if not pic.exists():
        from PIL import Image
        whole = Image.open(ROOT / "viewer/web/sprite.webp").convert("RGB"); N = whole.width // c; sheet = Image.new("RGB", (cols * N, rows * N))
        for i, t in enumerate(thumbs):
            x, y = t % c * N, t // c * N; sheet.paste(whole.crop((x, y, x + N, y + N)), (i % cols * N, i // cols * N))
        sheet.save(pic, lossless=True, quality=100, method=6)
    return publish("/wiki/thumb/" + pic.name, pic), cols, rows


def spot(i, cols, rows):
    """Where picture i of a sheet is, as a CSS background position in percent."""
    return round(i % cols * 100 / max(1, cols - 1), 3), round(i // cols * 100 / max(1, rows - 1), 3)


def calculated(name):
    """The address of the complete calculated characters of a series (transcripts/generated/, one sign for each number from 0), or nothing."""
    f = ROOT / f"transcripts/generated/{name}.txt"
    return publish(f"/wiki/said/{name}.txt", f, "text/plain; charset=utf-8") if name in ("nil", "point", "lee", "el", "ria") and f.exists() else ""


@cache   # used by the pages, the timeline, the wall and the sound viewer
def twitter_clips(name):
    """Publishes the list of a series in CLIPS. Returns its numbers, the list's address, and the function that picks a clip from it."""
    title, folder, pattern, _, said = CLIPS[name]
    found, letters, rows = {}, {}, []
    if said:
        with open(ROOT / "transcripts" / said, encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        col = next(c for c in ("sound", "transcript", "ours") if c in rows[0])
        letters = {int(r.get("position") or r["number"]): r[col] for r in rows if len(r[col] or "") == 1 and (r.get("position") or r.get("number"))}
        if col == "sound":   # CAB and MUL: "sound" is this project's code for one of 19 recordings, not a spoken letter
            letters = {int(r["number"]): f"static, the letter {r['letter']}" if r["letter"] else "the handshake" for r in rows}
    where = {r["file"]: int(r["position"]) for r in rows} if not pattern else {}
    for f in (ROOT / folder).iterdir() if (ROOT / folder).is_dir() else []:
        m = pattern and re.fullmatch(pattern, f.name)
        if m or f.name in where:
            found[int(m[1]) if m else where[f.name]] = f
    if not found:
        problems.append(f"no clips for {name} in {folder}")
        return [], None, None
    numbers = sorted(found)
    url, pick = clips(name, "", title, [(n, found[n]) for n in numbers], [letters.get(n, "") for n in numbers])
    return numbers, url, pick


def picker(name, start=None):
    """Previous, next, a number to type or a list to press, for the series called name. Its details are fetched on first use."""
    menu = titles = ""
    if name in FIRST_CHANNEL:
        parts, first = first_channel(name, start)
        if not parts:
            return None, None
        held, titles = sum(n for _, _, n, *_ in parts), " data-titles" if name != "brill" else ""
        menu = f'<label>{"Season" if titles else "Part"} <select data-part>' + "".join(f"<option>{esc(l.removeprefix('Season '))} ({n:,})</option>" for l, _, n, *_ in parts) + "</select></label>"
        note = FIRST_CHANNEL[name].format(f"{held:,}")
    elif name in CLIPS:
        numbers, url, pick = twitter_clips(name)
        if not numbers:
            return None, None
        posted, first = CLIPS[name][3], pick(start)
        held, gaps = len(numbers), missing(numbers)
        parts = [("", url, held, numbers[0], numbers[-1])]
        note = (f"The series has {posted:,} numbers. {held:,} clips are held" if posted and posted != held else f"All {held:,} clips are held" if posted else f"{held:,} clips are held") + f", numbered {numbers[0]} to {numbers[-1]}."
        if gaps:
            note += f" Not saved: {spoken_list(gaps)}."
    else:
        items = [(k, v) for k, v in videos.items() if series_of(k) == name]
        short = lambda v: re.sub(r"^(AZO|FORM|OR) ", "", v["label"])
        sheet = cut([k for k, _ in items])
        url = series_file(name, [dict(k=k, n=short(v), t=v["title"], d=clock(v["duration"]), s={x: v["src"][x] for x in ("webm", "mp4") if x in v["src"]},
                                      sheet=sheet, **dict(zip("xy", spot(i, *sheet[1:]))))
                                 | (dict(p=[v["pixels"]["src"], v["pixels"]["frames"], row_length(k, v["pixels"])]) if v.get("pixels") else {}) | (dict(a=1) if k in heard() else {}) | (dict(f=1) if "flash" in v else {}) for i, (k, v) in enumerate(items)])
        first, held, numbers = None, len(items), [int(re.match(r"\d+", short(v))[0]) for _, v in items]
        gaps = missing(numbers) if name != "or" else []
        parts = [("", url, held, min(numbers), max(numbers))]
        note = (f"Not held: {spoken_list(gaps)}." if gaps else "")
    entry = '<label>Number <input inputmode="numeric" autocomplete="off" enterkeyhint="go" size="6" data-go></label>' if held > 20 else ""
    note = f'<p class="dim">{esc(note.strip())}</p>' if note.strip() else ""
    begin = f' data-start="{first["part"]},{first["at"]}"' if first else ""
    told = f' data-said="{said}"' if (said := calculated(name)) else ""
    many = '<button data-random>Random</button>' if held > 60 else ""
    return (f'<div class="queue" data-parts="{esc(json.dumps(parts, separators=(",", ":")))}"{titles}{begin}{told} hidden><p class="head"><b>Playlist</b> <span>{held:,} videos</span><label><input type="checkbox" data-on>Play the next one</label></p>'
            + (f'<div class="find">{menu}{entry}{many}</div>' if menu or entry or many else "") + '<div class="list" tabindex="0" aria-label="Playlist"><div></div></div></div>', f'<p class="dim" role="status"></p>{note}'), first


def still(clip):
    """A picture from half a second into a short clip, to show before it plays."""
    small = HERE / "_thumbs" / f"clip-{tag(str(clip.relative_to(ROOT)).encode())}.png"
    if not small.exists():
        small.parent.mkdir(exist_ok=True)
        try:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.5", "-i", clip, "-frames:v", "1", small], check=False)
        except OSError:   # no ffmpeg: the clip has no picture before it plays
            return ""
    return publish("/wiki/thumb/" + small.name, small) if small.exists() else ""


def clip_player(ref, caption=""):
    """The player for a series of short clips. NAME@NUMBER begins with that video. NAME@NUMBER@alone is that video without the playlist."""
    name, _, start = ref.partition("@")
    start, _, alone = start.partition("@")
    tools, v = picker(name, int(start) if start.isdigit() else None)
    if not v:
        return ""
    if start and str(v["number"]) != start:
        problems.append(f"{ref}: no such video to begin with")
    if alone:
        tools = None
    cap = f"<span class=\"note-first\">{inline(caption)}</span>" if caption else ""
    first = still(v["file"])
    sheet = f' style="--x:0%;--y:0%;--cols:1;--rows:1;--sheet:url({first})"' if first else ""
    silent = name in pages and "silent" in pages[name]["tags"]
    place = f'@{v["part"]}.{v["at"]}' if name in FIRST_CHANNEL else ""   # numbers can repeat there, so the place in the list goes with it, as the sound viewer writes it
    keys = ("" if silent else f'<a class="hear" href="/wiki/sound-viewer#clip/{name}/{v["number"]}{place}">View its sound</a>') + f'<a class="open" href="{v["src"]}">Open the file</a>'
    return unit("clip", f' data-clips="{name}"', sheet, f'<source src="{v["src"]}" type="{v["mime"]}">', v["title"], v["d"], v["say"], keys, tools, cap, flash=v["flash"])


def unit(kind, attrs, sheet, src, title, long, say, keys, tools, cap, after="", flash=False):
    """One video with its buttons under it and its playlist, if it has one, beside it. flash: its picture flashes (viewer/flashes.py), which stands on it before it plays.
    The button with the warning is there before the scripts have loaded. Without scripts wiki.css takes it away, and a line under the video says the same."""
    queue, notes = tools or ("", "")
    steps = '<button data-step="-1" aria-label="Previous video" title="Previous (P)">◀</button><button data-step="1" aria-label="Next video" title="Next (N)">▶</button>' if queue else ""
    return (f'<figure class="video {kind}"{attrs}{sheet}><div class="unit{" listed" if queue else ""}"><div class="player"><div class="screen"><video controls playsinline preload="none">{src}</video>'
            f'<button class="play"{"" if flash else " hidden"} aria-label="Play {esc(title)}, {long}{". Warning: the picture flashes" * flash}"><span class="flash"{"" if flash else " hidden"}>Warning: flashing picture</span><span class="badge">{long}</span></button></div>'
            f'<div class="deck"><p class="now"><b>{esc(title)}</b> <span class="say">{say}</span></p>{"<noscript><p>Warning: flashing picture</p></noscript>" * flash}<div class="keys">{steps}{keys}</div></div></div>{queue}</div>'
            f'<div class="about">{cap}{notes}</div>{after}</figure>')


@cache
def heard():
    """The player's videos that the sound viewer has: key -> (name of the sound's files, the first video with this sound). A video whose file was exchanged waits for viewer/sounds.py."""
    folder = ROOT / "viewer/sounds"
    index = json.loads((folder / "index.json").read_text()) if (folder / "index.json").exists() else {}
    return {k: (h, i["videos"][0]) for h, i in index.items() for k in i["videos"] if (folder / f"{h}.json").exists() and k in videos and videos[k]["audio"] == h}


def video(key, caption="", with_picker=True):
    v = videos.get(key)
    if not v:
        problems.append(f"unknown video {key}")
        return ""
    s = v["src"]
    kinds = [("webm", "video/webm"), ("mp4", "video/mp4")]
    src = "".join(f'<source src="{esc(s[k])}" type="{t}">' for k, t in kinds if k in s)
    group = series_of(key)
    keys = [k for k in videos if series_of(k) == group] if group else [key]   # the same sheet as the playlist's
    sheet, c, r = cut(keys)
    x, y = spot(keys.index(key), c, r)
    cap = f'<span class="note-first">{inline(caption)}</span>' if caption else ""
    name = group if with_picker else None
    tools = picker(name)[0] if name else None
    # Its composite, shown on request, and then for whichever video is picked.
    several = tools and any(v2.get("pixels") for k, v2 in videos.items() if series_of(k) == name)
    some = next((k for k, v2 in videos.items() if v2.get("pixels") and series_of(k) == name), None) if several else None
    off = "" if v.get("pixels") else " hidden"
    keys = ('<button data-picture hidden aria-expanded="false">Show the composite</button>' if some else f'<a class="maker" href="/viewer#composites/{key}"{off}>Open in the composite maker</a>') + f'<a class="deep" href="/3d#{key}"{off}>View its colors in 3D</a><a class="hear" href="/wiki/sound-viewer#{key}"{"" if key in heard() else " hidden"}>View its sound</a><a class="open" href="/viewer#{key}">Open in the player</a>'
    if group == "brother":
        keys += '<a href="/viewer#composites/series/brother@667.83">Open all 32 videos joined</a>'
    follow = composite(key if v.get("pixels") else some).replace("<figure ", "<figure hidden data-follow ", 1) if some else ""
    style = f' style="--x:{x:.3f}%;--y:{y:.3f}%;--cols:{c};--rows:{r};--sheet:url({sheet})"'
    return unit("", f' data-key="{key}"', style, src, v["title"], clock(v["duration"]), "", keys, tools, cap, follow, "flash" in v)


ROWS = {"series/breadth-0": 1214.118, "series/breadth-1": 1214.118} | {f"series/dual-{i}": 1538 for i in range(10)}   # frames to a row where the page gives another width than was measured on the frames: BREADTH leaves out 12 of every 102 places of a row of 1,376, and DUAL shows each of its 769 colors twice


def row_length(key, p):
    """The width a composite opens with, if its page asks for none."""
    return ROWS.get(key) or (p["widths"] or [round(p["frames"] ** .5)])[0]


def how_link(page):
    """A few words under every picture that lead a newcomer to how such pictures are made. (Not on that page itself.)"""
    return "" if drawing == page else f' (<a href="/wiki/{page}">how it works</a>)'


def composite(ref, caption=""):
    key, _, width = ref.partition("@")
    p = pixels.get(key)
    if not p:
        problems.append(f"unknown composite {key}")
        return ""
    title = videos[key]["title"] if key in videos else p.get("title") or f"all of {key.upper()}"
    width = float(width or row_length(key, p))
    cap = f"<span>{inline(caption)}</span>" if caption else ""
    return (f'<figure class="composite" data-src="{esc(p["src"])}" data-width="{width:g}" data-key="{key}" data-title="{esc(title)}">'
            f'<canvas role="img" aria-label="Composite of {esc(title)}"></canvas>'
            f'<label>Width <input type="range" min="2" max="{max(round(width * 1.1), min(1200, max(40, round(width * 2.5))))}" step="1" value="{round(width)}"><output>{width:g}</output><button data-reset hidden>Reset</button><button data-large>Enlarge</button></label>'
            f'<figcaption><span class="count">{p["frames"]:,}</span> {"videos" if key.startswith("clips/") else "frames"}, one pixel each{how_link("composites")} · <a class="maker" href="/viewer#composites/{key}@{width:g}">Open in the composite maker</a>{cap}</figcaption></figure>')


def angle(text, where):
    """Starting angle and switches after a 3D key: "1.2,0,1.5@solid@turn", in the form the 3D viewer's address has."""
    out = {}
    for part in filter(None, (x.strip() for x in text.split("@"))):
        if part in ("solid", "turn", "plain"):
            out[part] = "true"
        elif re.fullmatch(r"-?[\d.]+,-?[\d.]+(,[\d.]+(,-?[\d.]+,-?[\d.]+)?)?", part):
            out["view"] = part
        else:
            problems.append(f"{where}: can't read the 3D view @{part}")
    return out


@cache
def sent():
    """Address -> file, for everything that the steps in viewer/ have listed for the server."""
    return {r["url"]: r["path"] for r in json.loads((ROOT / "viewer/routes.json").read_text())}


def opens(line):
    """The closed line under a picture that opens the same thing in 3D, in the picture's place. Nothing is loaded before."""
    ref, _, views = line.strip().partition(" | ")
    pane = re.sub(r"<figcaption>.*?</figcaption>(?=</figure>$)", "", cloud(ref, " | " + views if views else ""), flags=re.S)
    if not pane: return ""
    c = clouds[ref.partition("@")[0]]; at = (c.get("model") or c.get("dots") or c["src"]).partition("?")[0]
    if at not in sent():
        problems.append(f"{ref}: the server has no {at}. Run nice python3 viewer/clouds.py"); return ""
    size = len(gzip.compress((ROOT / sent()[at]).read_bytes(), 7)) / 1e6   # as the server sends it
    pane = f'<details class="in3d"><summary><span>Open in 3D, to turn (loads {f"{size:.1f} MB" if size >= .1 else f"{max(1, round(size * 1000))} KB"})</span><span>Show the picture</span></summary>{pane}</details>'
    mark = tag(pane.encode()); panes[mark] = pane
    return f"<!--pane {mark}-->"


def cloud(ref, caption=""):
    key, _, rest = ref.partition("@")
    c = clouds.get(key)
    if not c:
        problems.append(f"unknown 3D composite {key}")
        return ""
    caption, *named = [x.strip() for x in re.split(r"\s\|\s", " " + caption)]
    start = angle(rest, key)
    views = ""
    for v in named:   # "Edge-on @1.2,0" makes a button
        name, _, how = v.partition("@")
        a = angle(how, key)
        if "view" not in a:
            problems.append(f"{key}: the 3D view called {name.strip()} needs an angle, such as @1.2,0")
            continue
        views += f'<button data-view="{a["view"]}"{" data-lit" if "solid" in a else ""}>{esc(name.strip())}</button>'
    cap = f"<span>{inline(caption)}</span>" if caption else ""
    size = f'{c["n"]:,} {c["unit"]}' + (f', {c["colours"]:,} different colors' if "colours" in c else "") if "n" in c else "from a picture"
    if "plain" in start:   # the drawing and the caption alone, as on the front page
        kind = " data-model" if "model" in c else f' data-dots="{c["n"]}"' if "dots" in c else " data-picture" if c.get("picture") else ""
        return (f'<figure class="cloud" data-key="{esc(key)}" data-title="{esc(c["title"])}" data-src="{esc(c.get("model") or c.get("dots") or c["src"])}"{kind}'
                f'{f' data-start="{start["view"]}"' if "view" in start else ""}{" data-turning" if "turn" in start else ""}>{space_box(c, start)}<figcaption>{cap}</figcaption></figure>')
    address = f'/3d#{esc(key)}' + (f'@{start["view"]}{",1" if start["view"].count(",") < 2 else ""}{"@solid" if "solid" in start else ""}' if "view" in start else "")
    def controls(buttons, line):
        """The buttons behind one closed line, with the automatic line about the picture. It is open when the caption speaks of the buttons."""
        names = "|".join(re.escape(n) for n in re.findall(r">([^<>]{3,})</button>", buttons))
        told = re.search(rf'\bbuttons?\b|\bpress|"(?:{names})"', html.unescape(caption), re.I)
        return f'<details class="controls"{" open" if told else ""}><summary>Controls</summary>{buttons}<p>{line}</p></details><figcaption>{cap or f"<b>{esc(c['title'])}</b>"}</figcaption></figure>'
    model = "model" in c   # a drawing made with tools/model.py: its parts get buttons, and its colours don't mean places
    lit = "".join(f'<button data-part="{i}" aria-pressed="{"true" if on else "false"}">{esc(n)}</button>' for i, (n, on) in enumerate(c["parts"])) if model else ""
    named = f'<div class="turn named">{views}</div>' if views else ""
    zoom = '<button data-spin aria-pressed="false">Turn</button><button data-zoom="1.3" aria-label="Zoom in">+</button><button data-zoom=".77" aria-label="Zoom out">−</button></div>'
    shown = f'{f' data-start="{start["view"]}"' if "view" in start else ""}{" data-turning" if "turn" in start else ""} data-title="{esc(c["title"])}">{space_box(c, start)}'
    if lit:
        turns = "".join(f'<button data-turn="{t}">{n}</button>' for t, n in zip(("corner 0", "blue 0", "red 0", "top 0") if c.get("front") else ("corner", "red–green", "blue–green", "red–blue"), ("Corner", "Front", "Side", "Top")))   # some drawings face the low end of blue
        return (f'<figure class="cloud" data-key="{esc(key)}" data-src="{esc(c["model"])}" data-model{shown}'
                + controls(f'{named}<div class="turn" role="group" aria-label="Parts to show">{lit}</div><div class="turn">{turns}{zoom}',
                           f'{esc(c["title"])}. Dragging turns it, and a name shows or hides that part. <a class="maker" href="{address}">Open it large</a>'))
    return (f'<figure class="cloud" data-key="{esc(key)}" data-src="{esc(c.get("dots") or c["src"])}"{f' data-dots="{c["n"]}"' if "dots" in c else " data-picture" if c.get("picture") else ""}{shown}'
            + controls(f'{named}<div class="turn"><button data-turn="corner">Corner</button><button data-turn="red–green" title="Seen from the side where blue is 255">From blue 255</button><button data-turn="blue–green" title="Seen from the side where red is 255">From red 255</button><button data-turn="red–blue" title="Seen from the side where green is 255">From above</button>'
                       f'<button data-solid aria-pressed="{"true" if "solid" in start else "false"}">Solid</button>{zoom}',
                       f'{esc(c["title"])} in 3D · {size} · each color is a place{how_link("3d-composites")} · dragging turns it · <a class="maker" href="{address}">Open in the 3D viewer</a>'))


def tiny(name, make, cloud=False):
    """A thumbnail for the gallery, made once: the whole picture, or the middle of one more than 2.5 times as long as wide. make() returns the picture.
    Returned with it: whether the picture is nearly one color, so that the gallery can say so."""
    f = HERE / "_thumbs" / f"gallery3-{tag(name.encode())}.webp"
    if not f.exists():
        from PIL import Image
        im = make().convert("RGB")
        if not cloud and max(b for _, b in im.resize((64, 64)).getextrema()) < 60:   # nearly black: brightened, or it looks broken
            top = max(b for _, b in im.getextrema()) or 1
            im = im.point(lambda v: min(255, v * 255 // top))
        w, h = im.size; cw, ch = min(w, math.ceil(h * 2.5)), min(h, math.ceil(w * 2.5)); a, b = (w - cw) // 2, (h - ch) // 2
        im = im.crop((a, b, a + cw, b + ch)); k = 320 / max(im.size)   # small pictures are enlarged by whole steps, so their pixels stay sharp
        im = im.resize((im.width * int(k), im.height * int(k)), Image.NEAREST) if k >= 1 else im.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), Image.LANCZOS)
        part = f.with_suffix(f".{os.getpid()}"); im.save(part, "webp", quality=80); part.replace(f)   # never half a file, if the build is stopped
    from PIL import Image
    with Image.open(f) as im:
        even = all(b - a < 14 for a, b in im.convert("RGB").getextrema())
    return dict(t=publish("/wiki/thumb/" + f.name, f)) | (dict(even=1) if even and not cloud else {})


def space_box(c, start):
    """A small picture for the box of a 3D view, seen from the same side. It stands there before the view starts and after it stops, and where there is no WebGL."""
    if "model" in c:   # drawn by tools/gallery_thumbs.mjs for the gallery
        made = sorted((HERE / "_thumbs").glob(f'gallery3-{c["key"].rpartition("/")[2]}-*.webp'), key=lambda f: f.stat().st_mtime)
        at = publish("/wiki/thumb/" + made[-1].name, made[-1]) if made else None
    else:
        src = c.get("dots", c.get("src", "")); f = sent().get(src.split("?")[0]); yaw, pitch = [float(x) for x in start.get("view", "-.62,.42").split(",")[:2]]
        at = tiny(f"still {src} {yaw} {pitch}", solid(ROOT / f, yaw, pitch), cloud=True)["t"] if f and "picture" not in c else None
    return f'<div class="space" style="background-image:url({at})"></div>' if at else '<div class="space"></div>'


def solid(p, yaw=-.62, pitch=.42):
    """A small picture of a 3D composite, seen from the corner as the 3D viewer opens it, or from another side. p is a .rgb or .dots file."""
    def make():
        import numpy as np
        from PIL import Image
        a = np.fromfile(p, np.uint8)
        if p.suffix == ".dots":   # see clouds.py: after four bytes a colour, the reds, the greens and the blues, each as steps from the one before
            m = len(a) // 8; a = np.stack([np.cumsum(a[m * (4 + c):m * (5 + c)], dtype=np.uint8) for c in range(3)], 1)
        else:
            a = a[:len(a) // 3 * 3].reshape(-1, 3)
        a = np.unique(a[::max(1, len(a) // 400_000)], axis=0); v = a / 255
        lo, hi = np.percentile(v, .2, axis=0), np.percentile(v, 99.8, axis=0); span = max(.04, (hi - lo).max())
        v = (v - (lo + hi) / 2) / span if span < .5 else v - .5   # as in the gallery: a small cloud is enlarged
        cy, sy, cp, sp = math.cos(yaw), math.sin(yaw), math.cos(pitch), math.sin(pitch)
        x, y, z = (v @ np.array([[cy, sp * sy, -cp * sy], [0, cp, sp], [sy, -sp * cy, cp * cy]])).T
        far = 3.4 - 1.2 * z; n = 320; im = np.full((n, n, 3), 23, np.uint8); o = np.argsort(-far)
        X, Y = ((n / 2 + q[o] * 1.2 / far[o] * n * 1.25).astype(int) for q in (x, -y)); size = 9 if len(a) < 300 else 5 if len(a) < 3000 else 3 if len(a) < 20000 else 2
        for i in range(size):
            for j in range(size):
                im[np.clip(Y + i, 0, n - 1), np.clip(X + j, 0, n - 1)] = a[o]
        return Image.fromarray(im)
    return make


def gallery():
    """Every composite there is, for the gallery page. Pictures come from gallery.yaml; what can be drawn from the videos comes from the player's data."""
    from PIL import Image
    Image.MAX_IMAGE_PIXELS = None
    out, spaces, homeless, sizes = {}, {c["key"]: c for c in clouds.values()}, [], {}
    files = sent()
    def add(page, item):
        if page not in pages:
            problems.append(f"gallery.yaml: no page called {page}")
        else:
            out.setdefault(page, []).append(item)
    listing = yaml.safe_load((HERE / "gallery.yaml").read_text()); shape, first_3d, first_model = (listing.pop(k) for k in ("_shape", "_first_3d", "_first_model"))
    views, undrawn = {k: [float(x) for x in at.split(",")[:3]] for q in pages.values() for k, at in re.findall(r"^(?:::image .*\| 3D:|::cloud)[ \t]+models/([\w-]+)@([-\d.,]+)", q["body"], re.M)}, []
    def photo(name, src, view=None):   # small pictures that only a browser can draw: tools/gallery_thumbs.mjs makes those listed in _thumbs/gallery.json
        view = view and [*view[:2], max(1.5, view[2] if len(view) > 2 else 1)]   # near enough to be seen at this size
        f = HERE / "_thumbs" / f"gallery3-{name}-{tag(f'2 {src} {view}'.encode())}.webp"
        if f.exists():
            return dict(t=publish("/wiki/thumb/" + f.name, f))
        undrawn.append(dict(file=f.name, src=src, view=view))
        return {}
    for page, rows in listing.items():
        page = str(page)   # 574016 is a page too
        for row in rows:
            kind, who, ref, label, *first = (x.strip() for x in row.split("|"))
            if who == "ours" and not first:
                problems.append(f"gallery.yaml: {ref} does not say who found the picture")
            p = next((c for c in (ROOT / ref, DOCS / ref) if c.is_file()), None)
            if not p:
                problems.append(f"gallery.yaml: missing {ref}")
                continue
            name, small = slug(p.stem), p
            if p.parent == DOCS and (whole := next((c for c in (p.with_name(p.stem + ".full" + x) for x in (p.suffix, p.suffix.lower())) if c.is_file()), None)):
                p = whole   # the community's wiki keeps a copy resized to 500 pixels beside the picture itself
            item = dict(id=name, kind=kind, who=who, label=label, src=publish("/wiki/file/" + str(p.relative_to(ROOT)), p))
            if first:
                item["first"] = first[0]
            if p.suffix == ".mp4":
                item |= dict(film=1) | photo(name, item["src"])
            else:
                im = Image.open(p)
                item |= dict(w=im.width, h=im.height) | tiny(str(p), lambda: im)
                if im.width * im.height > 16_000_000 and small != p:   # too large for a phone: the small copy is shown, and the link leads to the picture itself
                    item |= dict(show=publish("/wiki/file/" + str(small.relative_to(ROOT)), small), reduced=1)
                elif p.suffix.lower() == ".png" and (same := lossless(p)):
                    item["show"] = publish("/wiki/thumb/" + same.name, same)
            add(page, item)
    def drawn(p, width):
        def make():
            import numpy as np
            a = np.fromfile(ROOT / files[p["src"].split("?")[0]], np.uint8)
            if "/spoken/" in p["src"]:
                a = np.repeat(np.where(a < 36, a * 7, 0).astype(np.uint8), 3)
            a = a[:len(a) // 3 * 3].reshape(-1, 3)
            w = max(2, round(width)); a = a[:len(a) // w * w].reshape(-1, w, 3).astype(float)
            lo, hi = np.percentile(a, .5), np.percentile(a, 99.5)
            return Image.fromarray(((a - lo) * 255 / max(1, hi - lo)).clip(0, 255).astype(np.uint8))
        return make
    plain = lambda page, title, words: words if slug(title.replace("♐", "").replace("⊕", "")) in (page, slug(pages[page]["title"])) else title
    said = {k: w for q in pages.values() for k, w in re.findall(r"^::composite[ \t]+([^\s@|]+)@([\d.]+)", q["body"], re.M)}   # the width its page shows
    def live(page, key, title, p, unit="frames"):
        if p["frames"] <= 4_000_000 and p["frames"] > 1:
            width = float(said.get(key) or row_length(key, p))
            item = dict(id=key, kind="words" if key.startswith("spoken/") else "flat", who="live", label=plain(page, title, "Flat"), src=p["src"], n=p["frames"], width=width, unit=unit)
            if "end" in p:
                item["end"] = p["end"]
            elif re.fullmatch(r"clips/season-\d+", key):   # these colours are in the order of the season's playlist
                item["list"] = f"/wiki/series/original-series-{key.rpartition('-')[2]}.json"
            if p["frames"] <= 1_200_000 and p["src"].split("?")[0] in files:
                item |= tiny(p["src"], drawn(p, width))
            add(page, item)
        c = spaces.pop(key, None)
        if c:
            space(page, c, title)
    def space(page, c, title):
        item = dict(id="3d/" + c["key"], kind="3d", who="ours" if "model" in c else "live", label=plain(page, title, "3D"), space={k: c[k] for k in ("src", "dots", "model", "picture", "n") if k in c})
        if "model" in c:
            name = c["key"].rpartition("/")[2]; view = views.get(name, [-.62, .42, 1]); item |= photo(name, c["model"], view); item["space"]["view"] = view
            item["first"] = first_model.get(name) or first_3d.get(page)
            if not item["first"]:
                problems.append(f"gallery.yaml: who found the shape of {c['key']} is missing in _first_3d")
        elif page in first_3d:
            item["first"] = first_3d[page]
        if (f := files.get(c.get("dots", c.get("src", "")).split("?")[0])) and "picture" not in c:
            item |= tiny("3d2 " + c.get("dots", c.get("src")), solid(ROOT / f), cloud=True)
        add(page, item)
    for k, v in videos.items():
        if v.get("pixels"):
            name = series_of(k)
            v["pixels"]["end"] = v["pictureEnd"]   # so that a pixel can be turned into a moment
            page = name if name in pages else v["slug"] if v["slug"] in pages else v["slug"].rpartition("-")[0] if v["slug"].rpartition("-")[0] in pages else next((p["slug"] for p in pages.values() if p["folder"] in ("first-channel", "second-channel", "twitter", "stabilitory-newing", "disputed") and re.search(rf"^::(video|composite|cloud)[ \t]+{re.escape(k)}(?![\w-])", p["body"], re.M)), None)
            if page not in pages:
                homeless.append(k)
            if page in pages:
                sizes[page] = sizes.get(page, 0) + v["pixels"]["frames"]
                live(page, k, v["title"], v["pixels"])
    for s in manifest["series"]:
        live("sn-brother" if s["coll"] == "brother" else s["coll"], s["coll"], "All its videos joined", s["pixels"])
    for s in manifest["clips"]:
        live("original-series", s["key"], s["title"].removeprefix("Original series, ").capitalize(), s["pixels"], "videos")
    for s in manifest["clips"]:   # a season with a page of its own is listed there too, before its letters
        name = s["key"].partition("/")[2]
        if (home := name if name in pages else "season-7" if name.startswith("season-7") else None):
            live(home, s["key"], "As posted" if home == name else "As posted, " + name.removeprefix("season-"), s["pixels"], "videos")
    for s in manifest["spoken"]:
        live(s["key"] if s["key"] in pages else "original-series", "spoken/" + s["key"], f'Spoken characters, {s["title"].replace("Unnamed series, ", "")}', s["pixels"], "videos")
    for key, c in spaces.items():
        where, _, name = key.partition("/")
        page = {"newing-brother": "sn-brother", "newing-belt": "belt", "numbered": "numbered-second-channel", "stem-parts": "stem", "stem-rounds": "stem", "stem-squares": "stem", "stem-one-round": "stem", "dual-boxes": "dual"}.get(name, name if name in pages else name.split("-")[0])
        if where in ("all", "clips", "models") and page in pages and page != "colour-place":
            t = c["title"]
            for head in (pages[page]["title"] + ", ", pages[page]["title"] + ": ", pages[page]["title"].replace("⊕", "") + ", "):   # the page's name is shown beside it already
                if t.startswith(head) or t.startswith("♐" + head):
                    t = t[t.index(head) + len(head):]; t = t[:1].upper() + t[1:]
                    break
            space(page, c, t)
            if where == "clips" and c.get("unit") == "clips" and page != "stem":
                add(page, dict(id="flat/" + key, kind="flat", who="live", label="Flat, only the clips held", src=c["src"], n=c["n"], width=round(c["n"] ** .5), unit="videos") | tiny("held " + c["src"], drawn(c, round(c["n"] ** .5))))
        elif where == "clips" and name.startswith("season"):
            space("original-series", c, c["title"].removeprefix("Original series, ").capitalize())
    if homeless:
        print("not in the gallery, because no page shows them:", *homeless)
    order = [p["slug"] for f, *_ in SECTIONS for p in ordered(f)]
    names = {f: n for f, n, _ in SECTIONS}
    data = [dict(id=k, title=pages[k]["title"], group=names[pages[k]["folder"]], date=pages[k]["date"], state=pages[k].get("state"), told=state_words(pages[k], True) if pages[k].get("state") else None, shows=unlinked(str(pages[k].get("shows") or "")), frames=sizes.get(k), made=out[k]) for k in order if k in out]
    for made in out.values():   # whole series before their single videos
        made.sort(key=lambda i: i["who"] == "live" and not (i["label"].startswith("All") or i["id"].startswith("3d/all/")))
    for page, key in shape.items():   # a shape comes first, the flat picture second
        made = out[page]; one = next((i for i in made if i["id"] == key), None)
        if not one:
            problems.append(f"gallery.yaml: {page} has no version {key}")
            continue
        flat = next((i for i in made if i["kind"] == "flat"), None)
        made[:] = [one] + ([flat] if flat else []) + [i for i in made if i is not one and i is not flat]
    (HERE / "_thumbs/gallery.json").write_text(json.dumps(undrawn))
    if undrawn:
        print(f"{len(undrawn)} versions in the gallery have no thumbnail yet: run node tools/gallery_thumbs.mjs, then build again")
    path = SITE / "gallery.json"
    path.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")))
    script = publish("/wiki/assets/gallery.js", HERE / "assets/gallery.js")
    listed = publish("/wiki/gallery.json", path)
    return (f'<div class="gallery" data-list="{listed}"><link rel="preload" as="fetch" crossorigin href="{listed}"><p class="dim">Loading the list of pictures.</p><noscript>The gallery needs JavaScript. The page of each video shows its pictures without it.</noscript></div><script src="{ENGINE}" defer></script><script src="{script}" defer></script>')


def sound_viewer():
    """The sound viewer: every soundtrack we hold, and the notable places in them from sounds.yaml. viewer/sounds.py makes the files it reads."""
    folder, out, late = ROOT / "viewer/sounds", {}, []
    known = heard()
    for k, v in videos.items():
        if k not in known:
            late += [] if v["audio"].startswith("none") else [k]
            continue
        h, first = known[k]
        j = folder / f"{h}.json"
        url = publish(f"/wiki/sound/{h}.json", j)
        item = dict(k=k, h=h, t=v["title"], j=url, src=videos[first]["src"]["original"]) | (dict(same=videos[first]["title"]) if first != k else {})
        if (folder / f"{h}.bin").exists():   # its sizes are in the .json, so that one's tag does for both
            routes[f"/wiki/sound/{h}.bin"] = dict(url=f"/wiki/sound/{h}.bin", path=str((folder / f"{h}.bin").relative_to(ROOT)), mime="application/octet-stream", tag=url.partition("?v=")[2])
            item["b"] = url.replace(".json", ".bin")
        page = next((s for s in (series_of(k), v["slug"], v["slug"].rpartition("-")[0]) if s in pages), None) or next((p["slug"] for p in pages.values() if places(p).isdisjoint(("sound", "families", "pictures", "research")) and re.search(rf"^::(video|composite|cloud)[ \t]+{re.escape(k)}(?![\w-])", p["body"], re.M)), k)
        out.setdefault(page, dict(items=[]))["items"].append(item)
    for name in (*FIRST_CHANNEL, *CLIPS):
        if queue := (picker(name)[0] or ("",))[0]:
            out.setdefault(name, {})["clips"] = json.loads(html.unescape(re.search(r'data-parts="([^"]+)"', queue)[1]))
    made = {}   # the sounds that articles play with ::sound, so that each can be seen and slowed down too
    for p in pages.values():
        for ref, cap in re.findall(r"^::sound[ \t]+([^\s|]+)(?:[ \t]*\|[ \t]*(.*))?$", p["body"], re.M):
            if (ROOT / ref).is_file() and ref not in made:
                words = html.unescape(re.sub("<[^>]+>", "", inline(cap or Path(ref).stem)))
                made[ref] = dict(k="file/" + ref, h="file/" + ref, t=words if len(words) < 90 else words[:88].rsplit(" ", 1)[0] + " …", src=publish("/wiki/file/" + ref, ROOT / ref), page=p["slug"], pt=p["title"])
    for page, rows in yaml.safe_load((HERE / "sounds.yaml").read_text()).items():
        for row in rows:
            at, name, say, about = ([x.strip() for x in row.split(" | ")] + [str(page)])[:4]   # an address of two sounds has a | without spaces
            if str(page) not in out or about not in pages or not all(a.startswith("clip/") or a.partition("&")[0] in known for a in at.split("|")[:2]):
                problems.append(f"sounds.yaml: {page}: no such sound or page in {row[:60]}")
                continue
            out[str(page)].setdefault("places", []).append(dict(at=at, name=name, say=say, page=about, title=pages[about]["title"]))
    if late:
        print("not in the sound viewer until viewer/sounds.py has run:", len(late), "videos, such as", *late[:5])
    order = [(p["slug"], p["title"], n) for f, n, _ in SECTIONS for p in ordered(f)] + [(k, videos[k]["title"], "Without an article") for k in out if k not in pages]
    path = SITE / "sounds.json"
    path.write_text(json.dumps([dict(id=k, title=t, group=n, page=k if k in pages else None) | out[k] for k, t, n in order if k in out] + ([dict(id="articles", title="Sounds in the articles", group="Made by this project", page=None, items=list(made.values()))] if made else []), ensure_ascii=False, separators=(",", ":")))
    css, js = assets("sounds")
    return (f'{css}<div class="sounds" data-first="one-offs/lock" data-list="{publish("/wiki/sounds.json", path)}"><noscript>The sound viewer needs JavaScript.</noscript></div>{js}')


def decoding():
    """The controls of "Decoding, step by step": assets/decoding.js, and the data it reads."""
    made = lambda n: publish(f"/wiki/decoding/{n}.json", ROOT / f"analysis/decoding-view/{n}.json")
    icon = ROOT / "sources/community-wiki/docs/hearthstone-heroes-warcraft-2015-04-27.png"
    data = dict(port=pixels["one-offs/port"]["src"], cullet=pixels["one-offs/cullet"]["src"], lock=made("lock"), poem=made("poem"), holdout=made("holdout"), noises=publish("/wiki/decoding/holdout.bin", ROOT / "analysis/decoding-view/holdout.bin"), colour=publish("/wiki/decoding/lock-colour.bin", ROOT / "analysis/decoding-view/lock-colour.bin"), icon=publish(f"/wiki/file/{icon.relative_to(ROOT)}", icon))
    css, js = assets("decoding")
    return f'{css}<div id="decoding" hidden{"".join(f' data-{k}="{esc(v)}"' for k, v in data.items())}></div>{js}<noscript><p class="note">The controls need JavaScript. Without it every step is shown below, with still pictures for some of them.</p></noscript>'


def widgets(text, here):
    picked = set()   # only the first video of a series on a page gets the buttons for the rest
    def run(m):
        kind, ref, cap = m[1], m[2].strip(), (m[3] or "").strip()
        if kind == "video":
            short = ref.partition("@")[0] in {**CLIPS, **FIRST_CHANNEL}
            name = ref.partition("@")[0] if short else videos.get(ref) and series_of(ref)
            fresh, _ = name not in picked, picked.add(name)
            return "\n" + (clip_player(ref, cap) if short else video(ref, cap, fresh)) + "\n"
        if kind == "composite": return "\n" + composite(ref, cap) + "\n"
        if kind == "cloud": return "\n" + cloud(ref, cap) + "\n"
        if kind == "image": return "\n" + image(ref, cap) + "\n"
        if kind == "sound": return "\n" + sound(ref, cap) + "\n"
        if kind == "evidence": return f'\n<p class="evidence">{evidence(ref)}{" " + inline(cap) if cap else ""}</p>\n'
        if kind == "data": return "\n" + data(ref, cap) + "\n"
        if kind == "compared":   # the table analysis/compared-page/table.py makes
            css, js = assets("compared")
            return f'\n{css}\n{re.sub("<td>(partly )?solved</td>", r"<td>\1recovered</td>", (ROOT / ref).read_text(encoding="utf-8").strip())}\n{js}\n'   # its state is the word of the headers
        if kind == "catalogue":   # the table analysis/soundtracks-page/table.py makes, with catalogue.css and catalogue.js beside it. data-src names a sound file of the project
            css, js = assets("catalogue", (ROOT / ref).parent)
            table = re.sub(r'data-src="([^"]+)"', lambda s: f'data-src="{publish("/wiki/file/" + s[1], ROOT / s[1])}"', (ROOT / ref).read_text(encoding="utf-8").strip())
            return f'\n{css}\n{table}\n{js}\n'
        if kind == "bytes":   # type a word, see and hear it as sound: assets/bytes.js
            css, js = assets("bytes")
            return f'\n{css}<figure><div class="bytes" data-word="{esc(ref)}"><noscript>The drawing that can be changed needs JavaScript.</noscript></div>{f"<figcaption>{inline(cap)}</figcaption>" if cap else ""}</figure>{js}\n'
        if kind == "series": return "\n" + series_table(ref) + "\n"
        if kind == "chains": return chains.table(sys.modules[__name__], ref)   # proofs.md: every claim and the programs that prove it
        if kind == "part": return "\n" + part_of(ref, here) + "\n"
        if kind == "list": return "\n" + listing(ref, Path(here).stem) + "\n"
        problems.append(f"{here}: unknown widget ::{kind}")
        return ""
    for m in re.findall(r"^::(?!decoding|files|family|gallery|sounds|timeline|videos|wall)\w+[ \t]*$", text, re.M):
        problems.append(f"{here}: {m} needs something after it on the same line")
    text = re.sub(r"^::gallery[ \t]*$", lambda m: "\n" + gallery() + "\n", text, flags=re.M)
    text = re.sub(r"^::sounds[ \t]*$", lambda m: "\n" + sound_viewer() + "\n", text, flags=re.M)
    text = views.dates(sys.modules[__name__], text) if here == "timeline.md" else text
    text = re.sub(r"^::(timeline|wall)[ \t]*$", lambda m: "\n" + getattr(views, m[1])(sys.modules[__name__]) + "\n", text, flags=re.M)
    text = re.sub(r"^::videos[ \t]*$", lambda m: "\n" + videolist.table(sys.modules[__name__]) + "\n", text, flags=re.M)
    text = re.sub(r"^::decoding[ \t]*$", lambda m: "\n" + decoding() + "\n", text, flags=re.M)
    text = re.sub(r"^::files[ \t]*$", lambda m: "\n" + files() + "\n", text, flags=re.M)
    return re.sub(r"^::(\w+)[ \t]+([^|\n]+)(?:\|(.*))?$", run, text, flags=re.M)


def watchable(p):
    return bool(p["slug"] in {**CLIPS, **FIRST_CHANNEL} or re.search(r"^::video[ \t]", p["body"], re.M) or any(series_of(k) == p["slug"] for k in videos))


MONTHS = "January February March April May June July August September October November December".split()
STATES = {"solved": "form recovered", "partly solved": "partly recovered", "open": "open"}   # in the headers of the pages: what readers see
GROUPS = ("first", "second", "stabilitory-newing", "twitter", "ot", "disputed")


def state_words(p, whole=False):
    """The state of a page's picture as readers see it. "whole" adds what is unknown about a recovered one: "subject:" in the header, or its subject. The state of a text, or of a black video with a text in its sound, is about the wording."""
    shows, words = str(p.get("shows") or ""), STATES[p["state"]]
    if p["state"] != "solved":
        return words
    if shows.startswith(("Text:", "Black.")):
        return "wording recovered" + (", meaning unknown" if whole and shows.startswith("Black.") else "")
    return words + f', {p.get("subject", "subject unknown")}' * whole


def held_words(p):
    """How many videos, and how many of them we have, in a few words."""
    count, held = str(p.get("count") or 1), str(p.get("held") or "")
    if count == "1":
        return "1, not saved" if held == "none" else "1, saved"
    return count + ("" if not held else ", none saved" if held == "none" else ", all saved" if held in ("all", count) else f", {held} saved")


def day(d):
    return f"{'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()[int(d[5:7]) - 1]} {int(d[8:10])}, {d[:4]}" if d and re.fullmatch(r"\d{4}-\d\d-\d\d", d) else d or "unknown"


def long_day(d):
    """The date as the text of the pages writes it."""
    m = re.fullmatch(r"(\d{4})-(\d\d)-(\d\d)", str(d))
    return f"{'January February March April May June July August September October November December'.split()[int(m[2]) - 1]} {int(m[3])}, {m[1]}" if m else str(d)


def series_table(group):
    """Every page whose header has this group and a state, in the order they were posted."""
    if group not in GROUPS:
        problems.append(f"::series {group}: the groups are {', '.join(GROUPS)}")
    js = publish("/wiki/assets/series.js", HERE / "assets/series.js")   # a search over all these tables of a page
    rows = "".join(f'<tr><td><a href="/wiki/{p["slug"]}">{esc(p["title"])}</a></td><td>{day(p["date"])}</td><td>{esc(held_words(p))}</td>'
                   f'<td>{inline(str(p.get("shows") or ""))}</td><td class="state"><span data-state="{p["state"]}">{state_words(p).capitalize()}</span></td></tr>'
                   for p in sorted((p for p in pages.values() if p.get("group") == group and p.get("state") in STATES), key=lambda p: (p["date"] or "9999", p["title"])))
    return f'<table class="series"><thead><tr><th>Name</th><th>First posted</th><th>Videos</th><th>What it shows</th><th>State</th></tr></thead><tbody>{rows}</tbody></table><script src="{js}" defer></script>'


def listing(folder, but=None):
    """The pages of a section, with what each one is, how much of it we have, and what is still open. "but" is the page the list is on."""
    rows = ""
    for p in ordered(folder):
        if p.get("under"):
            rows += f'</ul><h3 id="{folder}-{slug(p["under"])}">{esc(p["under"])}{'<span id="disputed-text-hidden-in-colours"></span>' if p["under"] == "Text hidden in colors" else ""}</h3><ul class="pages">'
        rows += row(p) if p["slug"] != but else ""
    return f'<ul class="pages">{rows}</ul>'.replace('<ul class="pages"></ul>', "")


def elsewhere(folder):
    """The pages of other sections that belong to this subject too, below the section's own list."""
    return f'<h2 id="also">Related pages in other sections</h2><ul class="pages">{"".join(map(row, guests(folder)))}</ul>' if guests(folder) else ""


def credited(p):
    """Everybody named in the first column of the credits page's tables, in small letters."""
    who = [re.sub(r"\[([^]]*)\]\([^)]*\)|[*`]", r"\1", html.unescape(unlinked(m))) for t in re.findall(r"^\| Who \|.*\n\|[ :|-]+\n((?:\|.*\n)+)", p["body"], re.M) for m in re.findall(r"^\| *(.+?) *\|", t, re.M)]
    return sorted({n.strip().lower() for w in who for n in [re.sub(r"\s*\(.*?\)", "", w), *re.split(r",| and |\(|\)", w)] if n.strip()})


def row(p, ask=True):
    """One page in a list. data-more holds what the filter of "Find a page" reads and the list does not show: the summary, the words in "finds:", and for the credits everybody named there."""
    more = " ".join(([re.sub(r"[][*`]", "", str(p["summary"]))] if p.get("shows") else []) + [str(k) for k in p.get("finds") or []] + (credited(p) if p["slug"] == "credits" else []))
    facts = [p["date"], held_words(p) if p.get("state") else None, state_words(p) if p.get("state") else None]
    open_ = "".join(f'<span class="ask">Open: {q}</span>' for q in asked.get(p["slug"], []) if ask)
    return (f'<li{" data-play" if watchable(p) else ""}{f' data-state="{p["state"]}"' if p.get("state") else ""} data-tags="{esc("|".join(p["tags"]))}"{f' data-more="{esc(more)}"' if more else ""}><a href="/wiki/{p["slug"]}">{esc(p["title"])}</a>'
            f'{" <small>" + esc(" · ".join(str(f) for f in facts if f)) + "</small>" if any(facts) else ""}<span>{inline(str(p.get("shows") or p["summary"]))}</span>{open_}</li>')


def tag_link(t, words=None):
    return f'<a href="/wiki/tag/{slug(t)}">{esc(words or t)}</a>'


def tagged(t):
    """The pages with a tag, in menu order."""
    return [p for folder, *_ in SECTIONS for p in ordered(folder) if t in p["tags"]]


def tag_rules():
    """What each tag means, from the table in STYLE.md."""
    return {t.strip(): unlinked(m).strip() for names, m in re.findall(r"^\| ([^|]+) \| ((?:\[\[[^]]*\]\]|[^|])+) \|$", (HERE / "STYLE.md").read_text(encoding="utf-8"), re.M) for t in names.split(",")}


def tag_pages():
    """/wiki/tag/NAME for every tag in use: what the tag means, by the table in STYLE.md, and its pages, section by section."""
    rule = tag_rules()
    used = [t for ts in TAGS.values() for t in ts if tagged(t)]
    for t in used:
        found = tagged(t)
        body = "".join(f'<h2>{esc(name)}</h2><ul class="pages">{"".join(row(p, False) for p in here)}</ul>' for folder, name, _ in sorted(SECTIONS, key=lambda s: s[0] not in VIDEOS) if (here := [p for p in found if p["folder"] == folder]))
        rest = " · ".join(tag_link(o) for o in used if o != t)
        write(f"/wiki/tag/{slug(t)}", outside(frame(f"Tag: {t}", f'<article><p class="crumb"><a href="/wiki/all">Find a page</a></p><h1>{esc(t[0].upper() + t[1:])}</h1>'
              f'<p class="lead">{len(found)} page{"s" * (len(found) > 1)} with this tag. {f"It is given to a page when this holds: {esc(rule[t][0].lower() + rule[t][1:])}. " if t in rule else ""}A page has it only when it gives the evidence, so some may be missing.</p>{body}<p class="also">Other tags: {rest}</p></article>')))
    for was, t in OLD_TAGS.items():
        write(f"/wiki/tag/{slug(was)}", forward(slug(t), f"Tag: {t}"))


def public_address():
    """The address of the public repository, from repository.yaml, or nothing while it is not set."""
    if not CONF.get("files"):
        return ""
    at = re.sub(r"/(?:-/)?(?:blob|src/commit|raw/commit|raw|tree)/\{commit\}.*$", "", CONF["files"])
    if "{" in at:
        problems.append("repository.yaml: the address of the repository cannot be read from files:")
    return at


def public_folder():
    """What {repository} becomes on a page: where the project's folder can be had."""
    if not (at := public_address()):
        return "The address of the public copy is not set yet. Until then each program and output named in a note is opened by its link there, and [[files|All project files]] lists the others."
    return f"It is public at [{at}]({at}), where it can be saved as one .zip file, and `git clone {at}` copies it as well."


def corrections():
    """What {corrections} becomes on a page: where an error or a missing credit is reported."""
    at = public_address()
    if not at.startswith("https://github.com/"):
        return "The address for corrections will be given here when the public copy of this project is set."
    return f"Corrections are sent through the [Issues page of the public copy]({at}/issues) on GitHub. An issue there is public, and writing one needs a GitHub account."


def part_of(ref, here):
    """The text under a heading of another page, so that two pages show the same words: "PAGE#ID", where ID stands in a <span id="ID"> of the heading."""
    name, _, at = ref.partition("#")
    m = re.search(rf'^##+ [^\n]*<span id="{re.escape(at)}"></span>[^\n]*\n(.*?)(?=^##|\Z)', pages[name]["body"], re.M | re.S) if name in pages else None
    if not m:
        problems.append(f"{here}: ::part finds no heading {ref}")
    return wikilinks(m[1], here) if m else ""


def kin(family):
    """The pages with this family in "families:", in the order they were posted."""
    return sorted((p for p in pages.values() if family in p["families"]), key=lambda p: (p["date"] or "9999", p["title"]))


def family_table(f):
    """A family's members. How sure each link is comes from the page's own list: "- **Proven.** [[name]] ..."."""
    says = {name: a or b for a, b, name in re.findall(r"^- (?:\*\*(Starting point|Proven|Likely)\.\*\* |<!--(Proven|Likely)-->)\[\[([a-z0-9-]+)", f["body"], re.M)}   # the comment: a sentence above the list gives the word for all
    members = kin(f["slug"])
    if len(members) < 2:
        problems.append(f'{f["file"].name}: a family needs two pages or more')
    for name in sorted({p["slug"] for p in members} ^ set(says)):
        problems.append(f'{f["file"].name}: {name} is ' + ("not in this family by its header" if name in says else 'a member, but has no line that starts "- **Proven.** [[" or "- **Likely.** [["'))
    texts = f.get("texts") or {}   # a family of texts: what each member says, in place of what its picture shows
    rows = "".join(f'<tr><td><a href="/wiki/{p["slug"]}">{esc(p["title"])}</a></td><td>{inline(str(p.get("channel") or ""))}</td><td>{day(p["date"])}</td>'
                   f'<td>{inline(str(texts.get(p["slug"]) or p.get("shows") or p["summary"]))}</td><td class="tie">{says.get(p["slug"], "")}</td></tr>' for p in members)
    return f'<table class="series"><thead><tr><th>Name</th><th>Channel</th><th>First posted</th><th>{"Text found" if texts else "What it adds"}</th><th>{"Certainty" if texts else "Link"}</th></tr></thead><tbody>{rows}</tbody></table>'


def relatives(p):
    """For a page about a video: the rest of its group, without those its family line already leads to."""
    if p["folder"] not in ("first-channel", "second-channel", "twitter", "stabilitory-newing", "disputed") or not (p.get("family") or p.get("state")):
        return ""
    links = lambda ps: spoken_list([f'<a href="/wiki/{q["slug"]}">{esc(q["title"])}</a>' for q in ps])
    near = [q for q in ordered(p["folder"]) if q.get("family") == p.get("family") and q is not p and not set(q["families"]) & set(p["families"]) and (q.get("family") or q.get("state"))]
    name = p.get("family") or next(n for f, n, _ in SECTIONS if f == p["folder"])
    return f'<p class="also">Same group, {esc(name)}: {links(near)}.</p>' if near else ""


def questions():
    """Open questions on the pages of the ledger (ledger, ledger-...), by the pages their first column links to."""
    out = {}
    upto = "\n".join(p["body"] for s, p in sorted(pages.items()) if s.startswith("ledger"))
    for cell in re.findall(r"^\| ((?:\[\[[^\]]*\]\]|[^|\[])+) \|", upto, re.M):
        text = re.sub(r"\[\[([^]|]*)(?:\|([^]]*))?\]\]", lambda m: m[2] or (page_called(m[1]) or {"title": m[1]})["title"], cell)
        for slug_ in {q["slug"] for m in re.findall(r"\[\[([^]|]+)", cell) if (q := page_called(m))}:
            out.setdefault(slug_, []).append(re.sub(r"`([^`]+)`", r"<code>\1</code>", esc(text.strip())))
    return out


def places(p):
    """The section of a page and the folder of its file, which differ where its header has "section:"."""
    return {p["folder"], p["file"].parent.name}


def ordered(folder):
    """A section's pages in menu order: its guide, then group by group. The first page of each group carries the group's name in "under"."""
    groups = FAMILIES.get(folder, ())
    place = lambda p: groups.index(p["family"]) if p.get("family") in groups else -1
    out = sorted((p for p in pages.values() if p["folder"] == folder),
                 key=lambda p: (place(p), p.get("order", 50), p["date"] or "9999", p["title"].lower()))
    last = None
    for p in out:
        p["under"] = p["family"] if place(p) >= 0 and p["family"] != last else None
        last = p.get("family")
    return out


def guests(folder):
    """The pages that a section's menu shows although they belong to another section, or a second time in another group, from their "also:" lines."""
    return sorted((p for p in pages.values() if folder in p["also"]), key=lambda p: p["title"].lower())


def original(name):
    return f"/wiki/original/{slug(name)}"


def nav(current=None):
    at = current["slug"] if current else None
    out = [f'<a class="every" href="/wiki/{s}"{" aria-current=page" if at == s else ""}>{n}</a>' for s, n in (("all", "Find a page"), ("all#tags", "Tags"), ("activity", "Recent activity"), ("", "Home")) if s != "activity" or RECENT]
    above = {u for u, _ in HEADER}   # not a second time below
    short = lambda p: p.get("menu") or (p["title"][10].upper() + p["title"][11:] if p["title"].startswith("Test log: ") else p["title"])   # the logs stand under "Test logs" already
    for folder, name, _ in SECTIONS:
        if folder in CAPTIONS:
            out.append(f'<p class="cap">{CAPTIONS[folder]}</p>')
        here = current and current["folder"] == folder and f"/wiki/{at}" not in above
        first = "" if folder in pages else f'<li><a href="/wiki/{folder}"{" aria-current=page" if current and current["slug"] == folder else ""}>All pages of this section</a></li>'
        item = lambda p: f'<li><a href="/wiki/{p["slug"]}"{" aria-current=page" if current is p else ""}>{esc(short(p))}</a></li>'
        all_ = [p for p in ordered(folder) if f'/wiki/{p["slug"]}' not in above]
        if folder == "families":   # members are listed here and in their own section. wiki.js opens this one if the reader came through it
            lis = "".join(f'<li><details data-family="{f["slug"]}"{" open" if current is f else ""}><summary>{esc(f["title"])} <small>{len(kin(f["slug"]))}</small></summary><ul>'
                          f'<li><a href="/wiki/{f["slug"]}"{" aria-current=page" if current is f else ""}>About this family</a></li>{"".join(map(item, kin(f["slug"])))}</ul></details></li>' for f in all_)
            out.append(f'<details{" open" if here else ""}><summary>{esc(name)}</summary><ul>{first}{lis}</ul></details>')
            continue
        more = guests(folder)   # after the section's own pages
        both = [(p, p.get("family")) for p in all_] + [(p, p["also"][folder]) for p in more]   # a page can stand in two groups. wiki.js opens the one that the reader came through
        lis = "".join(item(p) for p, g in both if g not in FAMILIES.get(folder, ()))
        for g in FAMILIES.get(folder, ()):
            if inside := [p for p, its in both if its == g]:
                lis += f'<li><details{" open" if here and current.get("family") == g else ""}><summary>{esc(g)} <small>{len(inside)}</small></summary><ul>{"".join(map(item, inside))}</ul></details></li>'
        out.append(f'<details{" open" if here else ""}><summary>{esc(name)}</summary><ul>{first}{lis}</ul></details>')
    return "".join(out)


@cache
def nav_alone():
    """The menu of a page that is not in it, the same for all of these."""
    return nav()


def plain_signs(page):
    """Keep ♐ a letter, not a colored emoji: add the invisible "text" mark wherever it is shown, but not inside tags. Commands and programs (code, pre) and names of video files anywhere never get it, because they are copied, and no file has it in its name."""
    def mark(m):
        part, i = m.string, m.start()   # inside a tag: since the last ">" there is a "<", and a ">" follows
        return "♐" if part.find("<", part.rfind(">", 0, i) + 1, i) >= 0 and part.find(">", i) >= 0 else "♐\ufe0e"
    file = r"(?!\ufe0e|♐?[^\s<>\"♐]*(?: [^\s<>\"♐]+){0,3}?\.(?:mp4|webm|mkv)\b)"
    parts = re.split(r"(<(code|pre|script|style|textarea)\b[^>]*>.*?</\2>)", page, flags=re.S)   # text, block, name of the block, text ...
    return "".join(re.sub("♐" + file, mark, s) if i % 3 == 0 else s.replace("♐\ufe0e", "♐") if i % 3 == 1 else "" for i, s in enumerate(parts))


ENGINE = f"/3d/cloud.js?v={tag((ROOT / 'viewer/web/cloud.js').read_bytes())}"   # draws the 3D pictures. Listed by viewer/clouds.py


def icons():
    """The picture in LOCK, drawn for each size by tools/icon.py."""
    asset = lambda n: publish("/wiki/assets/" + n, HERE / "assets" / n)
    return "".join(f'<link rel="icon" type="image/png" sizes="{n}x{n}" href="{asset(f"icon-{n}.png")}">' for n in (16, 32, 48)) + f'<link rel="apple-touch-icon" href="{asset("icon-180.png")}">'


def frame(title, body, current=None, wide=False, said=""):
    """A whole page. said: its description, if it has no first sentences to take it from. current: the page, or dict(folder=, slug=) for one that the builder makes, so that the menu can mark it."""
    at = f'/wiki/{current["slug"]}' if current else None
    tools = "".join(f'<a href="{u}"{" aria-current=page" if u == at else ""}>{n}</a>' for u, n in HEADER)
    asset = lambda n: publish("/wiki/assets/" + n, HERE / "assets" / n)
    # For search engines and for the preview of a link elsewhere: the first sentences of the page
    lead = re.search(r'<p class="lead">(.*?)</p>' if at != "/wiki/" else r"<p>(.*?)</p>", body, re.S)
    said = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", lead[1]))).strip() if lead else said
    about = f'<meta name="description" content="{esc(said)}"><meta property="og:title" content="{esc(title if at != "/wiki/" else "Unfavorable Semicircle")}"><meta property="og:description" content="{esc(said)}"><meta property="og:site_name" content="Unfavorable Semicircle">' if said else ""
    # A size such as 700 × 700 stays on one line in the first sentences and in captions
    body = re.sub(r'<p class="lead">.*?</p>|<figcaption.*?</figcaption>', lambda m: re.sub(r"(?<=\d) × (?=\d)", "\u00a0×\u00a0", m[0]), body, flags=re.S)
    return plain_signs(f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title) + " · " if at != "/wiki/" else ""}Unfavorable Semicircle</title>{about}
{icons()}<link rel="stylesheet" href="{asset('wiki.css')}"><script src="{asset('wiki.js')}" defer></script></head>
<body data-index="{publish('/wiki/search.json', SITE / 'search.json')}" data-texts="{publish('/wiki/search-text.json', SITE / 'search-text.json')}" data-numbers="{publish('/wiki/search-numbers.json', SITE / 'search-numbers.json')}" data-search="{asset('search.js')}" data-engine="{ENGINE}">
<a class="skip" href="#main">Skip to the page</a>
<header class="top"><a class="home" href="/wiki/">Unfavorable Semicircle</a>
<form role="search"><input type="search" placeholder="Search the wiki" aria-label="Search the wiki" autocomplete="off"><ul id="hits" hidden></ul></form>
<button id="menu" aria-expanded="false" aria-controls="tools side">Menu</button>
<nav id="tools" aria-label="Site">{tools}</nav></header>
<div class="shell"><nav id="side" aria-label="Wiki pages">{nav(current) if current else nav_alone()}</nav>
<main id="main"{' class="wide"' if wide else ''}>{body}<footer><a href="/wiki/report">Report an error or a missing credit</a></footer></main></div></body></html>""")


def bare(title, body):
    """A small page without the menu, for the thousands that hold one record each."""
    asset = lambda n: publish("/wiki/assets/" + n, HERE / "assets" / n)
    return plain_signs(f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · Unfavorable Semicircle</title>{icons()}<link rel="stylesheet" href="{asset('wiki.css')}"></head>
<body><div class="shell"><main id="main">{body}</main></div></body></html>""")


def forward(new, title=None):
    """The page at an address that has moved. Its own link is relative, so that it works in any folder of a plain file host, and moved.js takes the part after # along. title: where it leads, if new is more than the name of a page."""
    says = "This name leads to" if title else "This page is now part of"
    new, title = esc(new), esc(title or pages[new]["title"])
    asset = publish("/wiki/assets/moved.js", HERE / "assets/moved.js")
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{title}</title><link rel="canonical" href="{new}"><script src="{asset}"></script>'
            f'<meta http-equiv="refresh" content="1; url={new}"></head><body><p>{says} <a href="{new}">{title}</a>.</p></body></html>')


def signs(body):
    """Beside every heading and folded block stands its address. wiki.js makes a press copy it. A former address of a heading that is its present one too is dropped, since an address may stand only once on a page."""
    have = set(re.findall(r'<h[23] id="([^"]+)"', body))
    body = re.sub(r'<span id="([^"]+)"></span>', lambda m: "" if m[1] in have else m[0], body)
    body = re.sub(r'(<h([23]) id="([^"]+)"[^>]*>.*?)(</h\2>)', r'\1<a class="mark" href="#\3"></a>\4', body, flags=re.S)
    return re.sub(r'(<details class="data[^"]*" id="([^"]+)">\s*<summary>.*?)(</summary>)', r'\1<a class="mark" href="#\2"></a>\3', body, flags=re.S)


def render(p):
    global drawing
    body, name = p["body"], p["slug"]
    drawing = name
    placed = re.findall(r"^::video[ \t]+([^\s|@]+)", body, re.M)
    if not any(v == name or v in videos and series_of(v) == name for v in placed):   # a series page always gets its player, even if the text doesn't place one
        first = name if name in CLIPS or name in FIRST_CHANNEL else next((k for k in videos if series_of(k) == name), None)
        body = f"::video {first}\n\n{body}" if first else body
    text = widgets(wikilinks(body, p["file"].name), p["file"].name)
    if p["folder"] == "families":
        text = re.sub(r"^- <!--(?:Proven|Likely)-->", "- ", re.sub(r"^::family[ \t]*$", lambda m: "\n" + family_table(p) + "\n", text, flags=re.M), flags=re.M)
    check_tables(text, p["file"].name)
    body, toc = md(text)
    body = file_links(body, p["file"].name)
    if name == "words":   # each term has an address, for the search
        body = re.sub(r"<p>(<strong>((?:(?!</?strong>)[^\n])+?)\.</strong>)", lambda m: f'<p id="term-{slug(html.unescape(re.sub(r"<[^>]+>", "", m[2])))}">{m[1]}', body)
    is_log = p["slug"].startswith("test-log-")
    body = shortened(explained(body) if is_log else body)
    body = signs(certain(folded(entries(body) if is_log else body)))
    body = chains.marks(sys.modules[__name__], p, body)
    body, used = cites.numbers(sys.modules[__name__], p, body, cited_by_id)
    for k in used:
        used_on.setdefault(k, []).append(name)
    check, programs = "", cites.checks_of(name, problems)
    if programs:
        check = cites.box(sys.modules[__name__], p, programs, body)
    unchecked = f'<p class="dim">{inline(cites.no_program()[name])}</p>' if not check and name in cites.no_program() and name not in cites.unsaid() else ""   # a program added later takes its place; a page that claims no result needs no such line
    given = cites.listing(sys.modules[__name__], p, used, cited_by_id)
    sift = (f'<div class="filter" id="sift"{f' data-with="{esc(json.dumps([[q, pages[q].get("menu") or pages[q]["title"]] for q in p["filter_with"]]))}"' if p.get("filter_with") else ""} hidden><input type="search" placeholder="{esc(p["filter"])}" aria-label="{esc(p["filter"])}">{"<button>Open all</button>" if is_log or "data whole" in body else ""}</div>'
            '<p class="dim" id="sifted" role="status"></p>') if p.get("filter") else ""
    posted = "First posted" if p.get("count") and not p.get("until") else "Posted"
    facts = [(k, long_day(p[v]) if v == "date" else p[v]) for k, v in ((posted, "date"), ("Where", "channel"), ("Length", "length"), ("Videos", "count"), ("Saved", "held")) if p.get(v)]
    if p.get("until"):
        facts[0] = (posted, " to ".join(f'<span style="white-space:nowrap">{long_day(d)}</span>' for d in (p["date"], p["until"])))
    facts += [(str(k), v) for k, v in (p.get("also_posted") or {}).items()]
    if p.get("state"):
        text = str(p.get("shows", "")).startswith(("Black.", "Text:"))   # a black video with a text in its sound has no picture: the state is that of the text
        facts.append(("Text" if text else "Picture", p.get("picture") or f'[[series|{state_words(p, True)}]]'))   # the series page says what these words mean
    if check:
        facts.append(("Check", f'<a href="#check-this-page">{len(programs)} program{"s" * (len(programs) > 1)}</a>'))
    box = "<dl class=facts>" + "".join(f"<div><dt>{k}</dt><dd>{inline(str(v))}</dd></div>" for k, v in facts) + (f'<div class="tags"><dt>Tags</dt><dd>{" · ".join(map(tag_link, p["tags"]))}</dd></div>' if p["tags"] else "") + "</dl>" if facts or p["tags"] else ""
    contents = ""
    if len(toc) > 2:
        # The smaller headings are shown only beside the text on a wide screen, under the section that is being read (wiki.js, wiki.css)
        under = lambda t: '<div class="sub">' + "".join(f'<a href="#{c["id"]}">{c["name"]}</a>' for c in t["children"]) + "</div>" if t["children"] and not is_log else ""
        contents = '<div class="rail"><nav class="toc" aria-label="On this page">' + "".join(f'<a href="#{t["id"]}">{t["name"]}</a>{under(t)}' for t in toc) + "".join(f'<a href="#{i}">{t}</a>' for i, t, on in (("check-this-page", "Check this page", check), ("sources-and-programs", "Sources and programs", given)) if on) + "</nav></div>"
    asks = asked.get(p["slug"], []) if not p["slug"].startswith("ledger") else []
    asks = f'<aside class="asks"><h2>Still open</h2><ul>{"".join(f"<li>{q}</li>" for q in asks)}</ul><p class="dim">From the <a href="/wiki/ledger">ledger</a>, which has the next steps.</p></aside>' if asks else ""
    if asks and (own := re.search(r'<h2 id="open-questions">.*?(?=<h2|\Z)', body, re.S)):   # a page with a section of this name gets the list there, and not a second heading
        body = body[:own.end()] + re.sub(r"<h2>Still open</h2>", "<p>Questions on this subject in the ledger:</p>", asks).replace("aside", "div") + body[own.end():]
        asks = ""
    # Pages that point here and that the text doesn't already point back to. A few at most, or it is only clutter.
    others = [q for q in mentioned.get(p["slug"], []) if q["slug"] not in p["links"] and q["slug"] not in p["families"]]
    also = '<p class="also">Also mentioned on ' + spoken_list([f'<a href="/wiki/{q["slug"]}">{esc(q["title"])}</a>' for q in others]) + ".</p>" if 0 < len(others) <= 5 else ""
    src = []
    for s in p.get("sources") or []:
        if (DOCS / f"{s}.md").is_file():
            src.append(f'<li>Community wiki: <a href="{original(s)}">{esc(s.replace("_", " "))}</a>, saved copy <a href="{LIVE}{quote(s)}" rel="noreferrer">(live page)</a></li>')
        elif re.match(r"https?://", s):
            s, _, note = s.partition(" | ")
            src.append(f'<li><a href="{esc(s)}" rel="noreferrer">{esc(note.strip() or s)}</a></li>')
        else:
            problems.append(f'{p["file"].name}: unknown source {s}')
    for s in p.get("evidence") or []:
        rel, _, note = s.partition("|")
        src.append(f'<li>{evidence(rel.strip())}{": " + inline(note.strip()) if note else ""}</li>')
    used = [e.partition("|")[0].strip() for e in p.get("evidence") or []] + [r.strip() for r in re.findall(r"^::(?:evidence|data)[ \t]+([^|\n]+)", p["body"], re.M)]
    ran = [] if p["slug"].startswith("test-log") else [f'<li><a href="{u}">{esc(t)}</a></li>' for u, t, text in log if re.search(rf"\[\[(?:{'|'.join(map(re.escape, [p['slug'], *p['was']]))})[]|#]", text) or any(e in text for e in used)]
    count = lambda n, one, many: [f"{n} {one if n == 1 else many}"] if n else []
    here = len(src) - len(p.get("evidence") or [])
    label = ", ".join(count(here, "source", "sources") + count(len(p.get("evidence") or []), "data or code file", "data and code files") + count(len(ran), "test", "tests"))
    belongs = "".join(f'<p class="kin">Part of <a href="/wiki/{k}">{esc(pages[k]["title"].replace("The ", "the ", 1))}</a>. {inline(str(pages[k]["shows"]).partition(". ")[0])}.</p>' for k in p["families"])
    # Somebody may land on any of these from a search, so each leads in one line to the page that says what the whole thing is, and to the terms.
    new = '<p class="kin">New here? <a href="/wiki/what-is-this">What is this?</a> · <a href="/wiki/words">Glossary</a></p>' if places(p).isdisjoint(("start", "research")) else ""
    foot = (f'<details class="sources" id="sources"><summary>{"Where this comes from, and how it was tested" if ran else "Where this comes from"} <small>{label}</small></summary>'
            + (f'<h3>Sources</h3><ul>{"".join(src[:here])}</ul>' if here else "") + (f'<h3>Data and code</h3><ul>{"".join(src[here:])}</ul>' if src[here:] else "")
            + (f'<h3>How it was tested</h3><ul>{"".join(ran)}</ul>' if ran else "") + '<p class="dim"><a href="/wiki/files">All project files</a></p></details>') if src or ran else ""
    sibs = ordered(p["folder"])
    i = sibs.index(p)
    step = "".join(f'<a href="/wiki/{q["slug"]}" rel="{r}"><small>{n}</small>{esc(q["title"])}</a>' for n, r, q in
                   (("Previous", "prev", sibs[i - 1] if i else None), ("Next", "next", sibs[i + 1] if i + 1 < len(sibs) else None)) if q)
    name = next(n for f, n, _ in SECTIONS if f == p["folder"])
    write(f'/wiki/{p["slug"]}', outside(frame(p["title"], f'<article><p class="crumb"><a href="/wiki/{p["folder"]}">{esc(name)}</a>{f' › <a href="/wiki/all#{p["folder"]}-{slug(p["family"])}">{esc(p["family"])}</a>' if p.get("family") else ""}</p><h1>{esc(p["title"])}</h1>'
          f'<p class="lead">{inline(p["summary"])}</p>{new}{belongs}{box}{contents}{sift}{body}{asks}{check}{unchecked}{given}{relatives(p)}{also}{foot}</article><nav class="step" aria-label="Neighboring pages">{step}</nav>', p, p.get("wide", False))))


def render_original(f):
    """A community page, unchanged in wording, with its links and pictures pointed at our copies."""
    text = re.sub(r"\{\{\\?#ev:youtube[^}]*\}\}", "", f.read_text(encoding="utf-8", errors="replace"))
    body, _ = md(text)
    by_url = {}
    if (REMOTE / "index.tsv").exists():
        for line in (REMOTE / "index.tsv").read_text().splitlines():
            code, mime, _, name, url = line.split("\t")
            if code == "200":
                by_url[url] = (REMOTE / name, mime)
    def fix(m):
        attr, u = m[1], html.unescape(m[2])
        local = unquote(u.split("#")[0].split("?")[0]).removeprefix("./").removeprefix(LIVE).lstrip("/")
        if u.startswith("#"):
            return m[0]
        if u in by_url:
            return f'{attr}="{publish("/wiki/file/remote/" + by_url[u][0].name, *by_url[u])}"'
        if local and local not in WITHHELD and (DOCS / f"{local}.md").is_file():
            return f'{attr}="{original(local)}"'
        if local and (DOCS / local).is_file() and not local.startswith(".."):
            q = (DOCS / local).resolve()
            if DOCS in q.parents:
                return f'{attr}="{publish("/wiki/file/" + str(q.relative_to(ROOT)), q)}"'
        return m[0] if re.match(r"https?://", u) else f'{attr}=""' if attr == "src" else f'{attr}="{LIVE}{quote(local)}"'
    body = re.sub(r'\b(src|href)="([^"]*)"', fix, body)
    ours = "".join(f'<li><a href="/wiki/{p["slug"]}">{esc(p["title"])}</a></li>' for p in pages.values() if f.stem in (p.get("sources") or []))
    head = (f'<aside class="note"><p><b>Saved copy of a community wiki page.</b> Written by its contributors and not changed here, except that links and pictures point to our copies{SHORTENED.get(f.stem, "")}. '
            f'<a href="{LIVE}{quote(f.stem)}" rel="noreferrer">Live page</a></p>{"<p>Our version:</p><ul>" + ours + "</ul>" if ours else ""}</aside>')
    write(original(f.stem), frame(f.stem.replace("_", " ") + " (community copy)", head + outside(f"<article>{body}</article>")))


def activity():
    """/wiki/activity: the last five days from git, newest first. Each day opens with its new and most changed pages; each change is one line that opens. wiki.js marks what is new since the reader's last visit."""
    import datetime
    from collections import Counter
    git = lambda *a: subprocess.run(["git", "-C", str(ROOT), "-c", "core.quotepath=off", *a], capture_output=True, text=True).stdout
    here = {p["slug"]: p for p in pages.values()}
    name = lambda f: here.get(Path(f).stem) if f.startswith("wiki/pages/") and f.endswith(".md") else None
    link = lambda p: f'<a href="/wiki/{p["slug"]}">{esc(p["title"])}</a>'
    when = datetime.datetime.fromtimestamp
    clock = lambda t: when(t).strftime("%-H:%M")
    picture = lambda f: f.lower().endswith((".png", ".jpg", ".webp")) and f.startswith(("analysis/", "findings/"))
    some = lambda xs, n: ", ".join(xs[:n]) + (f" and {len(xs) - n:,} more" if len(xs) > n else "")
    folder = lambda f: "/".join(f.split("/")[:min(f.count("/"), 3)])
    days = {}
    for c in git("log", "--since=5 days ago", *([f"{SINCE}^.."] if SINCE else []), "--no-renames", "--numstat", "--summary", "--format=%x01%ct%x02%s").split("\x01")[1:]:
        head, _, rest = c.partition("\n")
        t, _, subject = head.partition("\x02")
        t = int(t)
        born = set(re.findall(r"^ create mode \d+ (.+)$", rest, re.M))
        new, edits, pics, others = [], [], [], []
        for m in re.finditer(r"^(\d+|-)\t(\d+|-)\t(.+)$", rest, re.M):
            f, lines = m[3], sum(int(n) for n in m.group(1, 2) if n != "-")
            if page := name(f):
                if f in born:
                    new.append(page)
                elif lines:
                    edits.append((lines, page, f"+{m[1]} −{m[2]}"))
            elif f in born and (ROOT / f).exists():
                (pics if picture(f) else others).append(f)
        days.setdefault(when(t).date(), []).append((t, subject, new, sorted(edits, key=lambda e: -e[0]), pics, others))
    out = []
    for d, changes in days.items():
        fresh = list({p["slug"]: p for _, _, new, *_ in changes for p in new}.values())
        lines = Counter()
        for _, _, _, edits, *_ in changes:
            for n, p, _ in edits:
                lines[p["slug"]] += n
        worked = [link(here[s]) for s, _ in lines.most_common() if here[s] not in fresh and not s.startswith("test-log")]
        out.append(f'<h2 id="{d}">{d.strftime("%A, %B %-d, %Y")}</h2><p class="dim">{len(changes)} change{"s" * (len(changes) > 1)}</p>'
                   + (f"<p><b>New pages:</b> {some(list(map(link, fresh)), 30)}</p>" if fresh else "") + (f"<p><b>Most changed:</b> {some(worked, 10)}</p>" if worked else ""))
        shown = [next(iter(c[4])) for c in changes if c[4]][:6]   # one new picture from each of the latest changes that have any
        if shown:
            out.append('<div class="tiles drawn">' + md(widgets("\n".join(f"::image {f} | {Path(f).name}" for f in shown), "activity"))[0] + "</div>")
        for i, (t, subject, new, edits, pics, others) in enumerate(changes):
            if i == 40 and len(changes) > 50:
                out.append(f'<details class="data"><summary>{len(changes) - 40} earlier changes of this day</summary>')
            body = f'<p><b>New:</b> {", ".join(map(link, new))}</p>' if new else ""
            if edits:
                body += "<p><b>Edited:</b> " + some([f"{link(p)} <small>{n}</small>" for _, p, n in edits], 12) + "</p>"
            if pics:
                body += "<p><b>New pictures:</b> " + some([evidence(f) for f in pics[:6]] + [""] * (len(pics) - 6), 6) + "</p>"
            if others:
                top = Counter(map(folder, others)).most_common(3)
                body += "<p><b>Other new files:</b> " + ", ".join(f'<a href="/wiki/files#{quote(k)}/"><code>{esc(k or "(top)")}/</code></a> <small>{n:,}</small>' for k, n in top) + "</p>"
            out.append(f'<details class="entry" data-t="{t}"><summary><h3><time>{clock(t)}</time> {esc(subject)}</h3></summary>{body or "<p>No page changed and no file was added.</p>"}</details>')
        if len(changes) > 50:
            out.append("</details>")
    now = [(f.stat().st_mtime, name(l)) for l in (x[3:].split(" -> ")[-1].strip('"') for x in git("status", "--porcelain", "--", "wiki/pages").splitlines()) if name(l) and (f := ROOT / l).exists()]
    now = f'<p class="dim">Being edited at {clock(max(t for t, _ in now))}, and not listed yet: {some([link(p) for _, p in sorted(now, key=lambda x: -x[0])], 12)}.</p>' if now else ""
    total = sum(map(len, days.values()))
    write("/wiki/activity", outside(frame("Recent activity", f'<article id="activity"><h1>Recent activity</h1><p class="lead">The changes of the last five days, newest first. A line opens to show the pages, pictures and files it touched. The small numbers are lines added and removed.</p><p id="since" role="status" hidden></p>{now}'
          f'<nav class="toc" aria-label="Days">{"".join(f"""<a href="#{d}">{d.strftime("%A, %B %-d")}</a>""" for d in days)}</nav>'
          f'<div class="filter" id="sift" hidden><input type="search" placeholder="Filter the {total} changes" aria-label="Filter the changes"></div><p class="dim" id="sifted" role="status"></p>{"".join(out)}</article>', dict(folder=None, slug="activity"))))


def search_files():
    """search.json: every page, section, tool, test and glossary term, with its summary and headings. search-text.json: their words, section by section. wiki/assets/search.js reads both, the second one later."""
    def plain(s):
        s = re.sub(r"^::\w+[^|\n]*\|?|^\s*\|?[\s:|-]+$|</?[a-z][^>\n]*>", " ", s, flags=re.M)   # of a picture or video only its caption is kept
        s = re.sub(r"\[\[([^]|]+)\|([^]]*)\]\]", r"\2", s)
        s = re.sub(r"\[\[([^]]+)\]\]", lambda m: q["title"] if (q := page_called(m[1])) else m[1], s)
        s = re.sub(r"!?\[([^]]*)\]\([^)\s]*\)", r"\1", s)
        s = cites.MARK.sub("", s)
        s = re.sub(r"\s*\|(\s*\|)*\s*", " · ", re.sub(r"[ \t]*\n[ \t]*", "\n", re.sub(r"[*`](?! BRILL)|^[#>]+ ", "", s.replace("\\*", "*"), flags=re.M)).replace("|\n", "\n").replace("\n|", "\n"))
        return re.sub(r"\s+", " ", html.unescape(s)).strip(" ·")
    names, items, texts = {f: n for f, n, _ in SECTIONS}, [], []
    logs = {u.partition("#")[0] for u, *_ in log}   # a test log is found entry by entry, so that a hit opens the right one
    held = {}   # pages whose player takes the number of a video from the address (?video=12): for each part of the series, its numbers
    listed = lambda url: json.loads((SITE / url.removeprefix("/wiki/").partition("?")[0]).read_text(encoding="utf-8"))["n"]
    for name in FIRST_CHANNEL:
        held[name] = [(label if name == "original-series" else "", listed(url)) for label, url, *_ in giant(name)[0]]
    for name in CLIPS:
        held[name] = [("", twitter_clips(name)[0])]
    for k, v in videos.items():
        if (name := series_of(k)) and name not in (*FIRST_CHANNEL, *CLIPS) and (m := re.search(r"\d+", v["label"])):
            held.setdefault(name, [("", [])])[0][1].append(int(m[0]))
    held = {name: [(label, sorted(set(ns))) for label, ns in parts if ns] for name, parts in held.items()}
    numbers = {name: [min(ns[0] for _, ns in parts), max(ns[-1] for _, ns in parts)] for name, parts in held.items() if parts}
    for p in pages.values():
        u = f'/wiki/{p["slug"]}'
        fences = re.sub(r"^(```|~~~).*?^\1", lambda m: re.sub(r"^#", " #", m[0], flags=re.M), p["body"], flags=re.S | re.M)   # a comment in a program is not a heading
        parts = [fences] if u in logs else re.split(r"^(#{1,6} .+)$", fences, flags=re.M)
        flat = lambda ts: [x for t in ts for x in [t, *flat(t["children"])]]
        toc = flat(md("\n\n".join(wikilinks(h, "") for h in parts[1::2]))[1]) if len(parts) > 1 else []
        heads, body = [], [plain(parts[0])]
        at = iter(toc)
        for h, text in zip(parts[1::2], parts[2::2]):
            if re.match(r"#{2,3} ", h) and (t := next(at, None)):
                heads.append([t["id"], html.unescape(re.sub(r"<[^>]+>", "", t["name"])).strip()])
                body.append(plain(text))
            else:
                body[-1] += " " + plain(h + "\n" + text)
        called, parts_called = othernames.words(sys.modules[__name__], p["slug"])
        keys = [str(k) for k in p.get("finds") or []] + p["was"] + called
        if p["slug"] == "what-is-this":
            keys += ["unfavorable semicircle", "ufsc"]
        if p["slug"] == "credits":   # everybody named in its tables is found by name
            keys += credited(p)
        items.append(dict(u=u, t=p["title"], c=names[p["folder"]], s=plain(p["summary"]), **({"k": keys} if keys else {}), **({"a": parts_called} if parts_called else {}), **({"n": numbers[p["slug"]]} if p["slug"] in numbers else {}), **({"h": heads} if heads else {})))
        texts.append([""] if u in logs else body)
        if p["slug"] == "words":
            for t, said in terms(p["body"]):
                items.append(dict(u=f"{u}#term-{slug(t)}", t=t, c="Term", s=plain(said)))
                texts.append([plain(said)])
    for f, n, d in SECTIONS:   # the sections of the menu that have no guide among the pages
        if f not in pages:
            items.append(dict(u=f"/wiki/{f}", t=n, c="Section", s=plain(d)))
            texts.append([""])
    for u, t, said, called in TOOLS:
        items.append(dict(u=u, t=t, c="Tool", s=said, k=called))
        texts.append([said])
    for u, t, text in log:
        items.append(dict(u=u, t=t, c="Test", s=plain(text.partition("\n")[2].strip().partition("\n")[0])))
        texts.append([plain(text.partition("\n")[2])])
    # search-numbers.json: page -> its parts, each a name and its numbers in order, each number less the one before.
    titles = {name: [[label, [b - a for a, b in zip([0, *ns], ns)]] for label, ns in parts] for name, parts in held.items() if parts}
    for name, what in (("search", items), ("search-text", texts), ("search-numbers", titles)):
        (SITE / f"{name}.json").write_text(json.dumps(what, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")


def terms(body):
    """The entries of the glossary: (term, definition)."""
    return [(re.sub(r"\[([^]]*)\]\([^)\s]*\)", r"\1", unlinked(t)), said) for t, said in re.findall(r"^\*\*([^*\n]+?)\.\*\* +(.+)$", body, re.M)]   # a term may be a link


def main():
    global pages, videos, pixels, manifest, cited, tested, ours, links, clouds, log, asked, moved, mentioned, cited_by_id, used_on
    listed = ROOT / "viewer/web/3d.json"   # made by viewer/clouds.py
    clouds = {c["key"]: c for c in json.loads(listed.read_text())} if listed.exists() else {}
    manifest = json.loads((ROOT / "viewer/web/manifest.json").read_text())
    videos = {f'{v["coll"]}/{v["slug"]}': v for v in manifest["videos"]}
    pixels = {k: v["pixels"] for k, v in videos.items() if v.get("pixels")} | {s["coll"]: s["pixels"] for s in manifest.get("series", [])} \
        | {c["key"]: c["pixels"] | dict(title=c["title"]) for c in manifest.get("clips", [])}   # the original series, one colour per video
    ours = ids()
    links = json.loads((HERE / "links.json").read_text()) if (HERE / "links.json").exists() else {}
    for k, v in videos.items():
        flashes(k, "flash" in v)
    pages = load()
    checks.log_table(problems)
    for p in pages.values():   # "file | text: more text" in a page's header is read as a pair by YAML
        if p.get("evidence"): p["evidence"] = [e if isinstance(e, str) else ": ".join(map(str, *e.items())) for e in p["evidence"]]
    moved = moves()
    othernames.read(sys.modules[__name__])
    mentioned = mentions()
    cited = {}
    for p in pages.values():
        for r in [e.partition("|")[0].strip() for e in p.get("evidence") or []] + re.findall(r"^::(?:evidence|data)[ \t]+([^|\n]+)", p["body"], re.M) + [unquote(m) for m in re.findall(r"\]\(/wiki/(?:file|code)/([^)#?\s]+)", p["body"])]:
            cited.setdefault(r.strip(), []).append((p["slug"], p["title"]))
    cited_by_id, used_on = cites.load(problems), {}   # the citations: id -> its fields; id -> the pages whose text has it
    for c in cited_by_id.values():
        if page := page_called(c["of"]):
            for r in {c.get("program"), c.get("output")} - {None}:
                cited.setdefault(r, []).append((page["slug"], page["title"]))
        else:
            problems.append(f"cites/{c['of']}.yaml: there is no page {c['of']}, and none that was called so")
    for f in sorted(cites.CHECKS.glob("*/")):
        if f.name not in pages and f.name != "shared":   # shared holds the steps that several programs import
            problems.append(f"checks/{f.name}: there is no page {f.name}")
    problems.extend(f"checks/{t}: there is no page {s}" for t in ("no-program.tsv", "no-citation.tsv") for s in cites.no_program(t) if s not in pages)
    SITE.mkdir()
    for name in ("_thumbs", "_code"):   # not in Git, so absent from a new copy of the repository
        (HERE / name).mkdir(exist_ok=True)
    log = tests()
    search_files()
    tested = {}
    for u, t, text in log:
        for rel in dict.fromkeys(m.rstrip(".") for m in re.findall(r"(?:analysis|checks|findings|sources|tools|transcripts|viewer)/[\w./+-]+", text)):
            tested.setdefault(rel, []).append((u, t))
    asked = questions()
    for p in sorted(pages.values(), key=lambda p: p["slug"] == "files"):   # the list of files comes last: it leads to the page of every file that has one
        if p["slug"] == "files":
            cites.records(sys.modules[__name__], cited_by_id, used_on)   # before the list of files too
        render(p)
    for old, new in moved.items():   # the server only hands out files, so an old address is a page that sends the reader on
        write(f"/wiki/{old}", forward(new))
    othernames.write(sys.modules[__name__])
    originals = sorted(f for f in DOCS.glob("*.md") if f.stem not in WITHHELD)
    for f in originals:
        render_original(f)
    home = checks.fill((HERE / "pages/home.md").read_text(encoding="utf-8"), "home.md", problems)
    check_tables(wikilinks(home, "home.md"), "home.md")
    cards = "".join(f'<section><h2><a href="/wiki/{f}">{esc(n)}</a> <small>{len(ordered(f))}</small></h2><p>{inline(d)}</p></section>' for f, n, d in SECTIONS if ordered(f))
    write("/wiki/", frame("Wiki", md(widgets(wikilinks(home, "home.md"), "home.md"))[0].replace("<p>SECTIONS</p>", f'<div class="cards">{cards}</div>'), dict(folder=None, slug="")))

    for f, n, d in SECTIONS:   # every section has a page at its own address: its guide, if there is a page of that name, or the list of its pages
        if f not in pages:
            write(f"/wiki/{f}", outside(frame(n, f'<article><p class="crumb"><a href="/wiki/all">Find a page</a></p><h1>{esc(n)}</h1><p class="lead">{inline(d)}</p>{listing(f)}{elsewhere(f)}</article>', dict(folder=f, slug=f))))
    old = lambda f: "".join(f'<span id="{i}"></span>' for i in OLD_GROUPS.get(f, ()))
    every = "".join(f'<section><h2 id="{f}">{old(f)}{esc(n)}</h2><p class="dim">{inline(d)}</p>{listing(f)}</section>' for f, n, d in SECTIONS if ordered(f))
    was = lambda t: "".join(f' data-was="{esc(o)}"' for o, n in OLD_TAGS.items() if n == t)
    picks = "".join(f'<fieldset><legend>{esc(k)}</legend>' + "".join(f'<label><input type="checkbox" value="{esc(t)}"{was(t)}><span>{esc(t)} <small>{len(tagged(t))}</small></span></label>' for t in ts if tagged(t)) + "</fieldset>" for k, ts in TAGS.items())
    means = tag_rules()
    meanings = "".join(f'<li>{tag_link(t)} <small>{len(tagged(t))}</small><span>{esc(means.get(t, ""))}</span></li>' for ts in TAGS.values() for t in ts if tagged(t))
    tag_pages()
    write("/wiki/tag/text-in-colours", forward("text-in-colors", "Tag: text in colors"))   # the address until the change to American spelling
    write("/wiki/all", outside(frame("Find a page", '<article><h1>Find a page</h1><p class="lead">Every page, with what it is, how much of it is held, and what is still open.</p>'
          '<p class="filter"><input type="search" id="find" placeholder="A name, a year, or any word" aria-label="Filter the pages"> <label><input type="checkbox" id="playable"> Has videos to watch</label> <label>Show <select id="which"><option value="">everything</option><option value="solved">recovered</option><option value="partly solved">partly recovered</option><option>open</option><option value="ask">with a question in the ledger</option></select></label><button type="button" id="clear" hidden>Clear</button></p><p id="found" role="status"></p>'
          f'<details class="pick" id="tags"><summary>Tags<span id="chosen"></span></summary>{picks}<p class="filter"><label>Show the pages that have <select id="how"><option value="">all of these</option><option value="any">any of these</option></select></label></p><details open><summary>What each tag means</summary><ul class="pages">{meanings}</ul></details></details>'
          f'<div class="rail"><nav class="toc" aria-label="Sections">{"".join(f"""<a href="#{f}">{esc(n)}</a>""" for f, n, d in SECTIONS if ordered(f))}</nav></div><div id="every">{every}</div></article>', dict(folder=None, slug="all"))))
    if RECENT:
        activity()
    # Sent by the server for an address that does not exist (viewer/main.go). Its links work from any address.
    write("/wiki/not-found", frame("Address not found", '<article><h1>Address not found</h1><p class="lead">Nothing is kept at this address. This site describes Unfavorable Semicircle, a group of accounts that posted about 182,000 unexplained videos, mostly from 2015 to 2017.</p>'
          '<p>The page may have moved or been renamed. The search above covers every page, and <a href="/wiki/all">Find a page</a> lists them all. <a href="/wiki/what-is-this">The introduction</a> explains the subject, and <a href="/wiki/tools">Tools</a> describes the player, the composite maker and the other viewers.</p>'
          f'<script src="{publish("/wiki/assets/lost.js", HERE / "assets/lost.js")}" data-lost defer></script></article>'))
    # What the player and the 3D viewer need to link back: the page about each video.
    about_ = {}
    own = lambda p: any(series_of(k) == p["slug"] or k == f'one-offs/{p["slug"]}' for k in videos)
    for p in sorted(pages.values(), key=lambda p: 0 if own(p) else 2 if not places(p).isdisjoint(("families", "pictures", "ideas", "start", "creator", "research", "sound")) else 1):
        keys = re.findall(r"^::(?:video|composite|cloud|image .*\| 3D:)[ \t]+([^\s@|]+)", p["body"], re.M)
        keys = [k for k in videos if series_of(k) == p["slug"] or k == f'one-offs/{p["slug"]}'] + keys + [f'all/{p["slug"]}', f'clips/{p["slug"]}']
        for k in keys:
            about_.setdefault(k, [f'/wiki/{p["slug"]}', p["title"]])
    (SITE / "about.json").write_text(json.dumps(about_, ensure_ascii=False))
    publish("/wiki/about.json", SITE / "about.json", "application/json")
    sys.path.append(str(ROOT / "viewer"))   # the texts of the player, the composite maker and the 3D viewer come from the summaries of the pages
    import descriptions
    problems.extend(f"no description: {x}" for x in descriptions.make(about_, "--check" not in sys.argv, SITE) if RECENT or not x.startswith("activity:"))

    # Links within the site must lead to a file, and links to a heading must find one.
    for s in pages:
        for to in set(re.findall(r'href="(/wiki/[^"#?]*)', (SITE / f"{s}.html").read_text(encoding="utf-8"))):
            if unquote(html.unescape(to)) not in routes:
                problems.append(f"{s}: link to an address that isn't there, {to}")
    ids_ = {s: set(re.findall(r'\bid="([^"]+)"', (SITE / f"{s}.html").read_text(encoding="utf-8"))) for s in pages}
    shown_ = {f'{g["id"]}~{m["id"]}' for g in json.loads((SITE / "gallery.json").read_text()) for m in g["made"]}   # and links to a picture of the gallery, a picture
    for s in pages:
        for part in re.findall(r'href="/wiki/composite-gallery(?:\?[^"#]*)?#([^"]*~[^"]*)"', (SITE / f"{s}.html").read_text(encoding="utf-8")):
            for one in html.unescape(unquote(part)).split("|")[:2]:
                if "~".join(one.split("~")[:2]) not in shown_:
                    problems.append(f"{s}: link to a picture that isn't in the gallery, {one}")
        for to, part in re.findall(r'href="/wiki/([a-z0-9-]*)#([^"]+)"', (SITE / f"{s}.html").read_text(encoding="utf-8")):
            if to == "composite-gallery" and "~" in part:
                continue
            if to in ids_ and to not in ("files", "sound-viewer", "timeline-viewer", "clip-wall") and html.unescape(unquote(part)) not in ids_[to]:
                problems.append(f"{s}: link to a heading that isn't there, {to}#{part}")

    othernames.check(sys.modules[__name__], ids_)
    problems.extend(cites.lost(sys.modules[__name__], ids_))
    checks.log_index(SITE, problems)
    checks.nesting(SITE, pages, problems)
    checks.attributes(SITE, problems)
    checks.signs(SITE, problems)
    checks.addresses(SITE, problems)
    checks.composite(problems)
    checks.grades(problems)
    shown = {u.removeprefix("/wiki/code/") for u in done} | {r for p in pages.values() for r in re.findall(r"^::\w+[ \t]+([^|\n]+?)[ \t]*(?:\||$)", p["body"], re.M)}
    hide, note = checks.private(shown, problems)

    used = {s for p in pages.values() for s in p.get("sources") or []}
    redirects = {f.stem for f in originals if f.stat().st_size < 120 and "REDIRECT" in f.read_text(errors="replace")}
    lost = sorted({f.stem for f in originals} - used - redirects)
    print(f"{len(pages)} pages, {len(originals)} saved originals, {len(routes)} files")
    if lost:
        print(f"{len(lost)} community pages not used yet:", ", ".join(lost))
    for x in sorted(set(problems)):
        print("PROBLEM", hide(x))
    if note:
        print(note)
    print(cites.status(pages, cited_by_id)[0])
    if "--check" not in sys.argv:
        keep_converted()
        for f in (HERE / "_code").glob("*"):   # coloured code of files that have changed or gone
            if f.name not in used_code:
                f.unlink()
        if unseen:
            (HERE / "_thumbs/clips.list").write_text("\n".join(sorted(unseen)) + "\n")
            print(f"{len(unseen):,} short clips have no thumbnail yet: run nice python3 tools/clip_thumbs.py, then build again")
        path = ROOT / "viewer/routes.json"
        keep = [r for r in json.loads(path.read_text()) if not r["url"].startswith("/wiki")]
        for r in keep:   # the player's own files may have been edited since viewer/clouds.py listed them
            if r["path"].startswith("viewer/web/"):
                r["tag"] = tag((ROOT / r["path"]).read_bytes())
        new = path.with_suffix(".new")
        new.write_text(json.dumps(keep + list(routes.values()), ensure_ascii=False, separators=(",", ":")))
        old = LIVE_SITE.with_name(f"{SITE.name}-old")   # in this order, so that the site is never without its files. The server sees the new list by itself
        if LIVE_SITE.exists():
            LIVE_SITE.rename(old)
        SITE.rename(LIVE_SITE)
        new.replace(path)
        shutil.rmtree(old, ignore_errors=True)
    return bool(problems)


if __name__ == "__main__":
    lock = open(HERE / ".build.lock", "w")
    fcntl.flock(lock, fcntl.LOCK_EX)  # several people build at once: take turns
    for old in HERE.glob("_building-*"):  # left by a build that was killed. Only those whose process has ended
        pid = re.fullmatch(r"_building-(\d+)(-old)?", old.name)
        if pid and old.is_dir() and not old.is_symlink() and not Path("/proc", pid[1]).exists() and not (pid[2] and not LIVE_SITE.exists()):
            shutil.rmtree(old, ignore_errors=True)
    listed = ROOT / "viewer/web/manifest.json"
    if not listed.is_file() or '"slug"' not in listed.read_text(encoding="utf-8"):
        sys.exit("The videos have not been prepared in this copy. python3 wiki/text_only.py builds the wiki without them; README.md says how to get them.")
    try:
        sys.exit(main())
    finally:
        shutil.rmtree(SITE, ignore_errors=True)
