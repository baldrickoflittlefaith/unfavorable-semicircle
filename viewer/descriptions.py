#!/usr/bin/env python3
"""Describe every item of the player, the composite maker and the 3D viewer in plain words, and report those without a text or a link.
python3 viewer/descriptions.py            writes web/descriptions.json and the inventory analysis/tool-descriptions/items.tsv
python3 viewer/descriptions.py --check    writes nothing; ends with 1 if anything is missing

The texts come from descriptions.yaml and, for most items, from the wiki page about them. Run after clouds.py and spoken.py; rebuild.sh does.
The result: {"tools": {name: item}, "items": {key: item}}, where an item is [text, address, title of the page].
A page that names many items is stored once: a text that begins with "=" and a page name stands for the summary of that page.
"""
import csv, html, json, re, sys
from pathlib import Path
import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SITE = ROOT / "wiki/_site"
OUT = ROOT / "analysis/tool-descriptions/items.tsv"
PAGE = {"newing-brother": "sn-brother", "newing-belt": "belt", "numbered": "numbered-second-channel"}   # joined series whose name is not that of their page
DOUBT = "The account that posted this is disputed: a list of real accounts, posted from the first channel's page in 2019, leaves it out."
CHOSEN = {"nil": "They were selected by a random number generator (proven), so they hold no message.", "brill": "No message was found, and how the characters were selected is not known."}
CHOSEN["point"] = CHOSEN["nil"]
TOOLS = "sound-viewer clip-wall composite-gallery compared timeline-viewer decoding files coverage tools audio-composites".split()   # tools that are pages of the wiki


def plain(t):
    """A summary without its markup."""
    t = re.sub(r"\[\[(?:[^]|]*\|)?([^]]*)\]\]", r"\1", str(t))
    return re.sub(r"\[([^]]*)\]\([^)]*\)", r"\1", t).replace("**", "").replace("`", "").strip()


def load_pages():
    pages = {}
    for f in (ROOT / "wiki/pages").rglob("*.md"):
        m = re.match(r"---\n(.*?)\n---\n", text := f.read_text(encoding="utf-8"), re.S)
        if m:
            pages[f.stem] = yaml.safe_load(m[1]) | {"body": text[m.end():]}
    return pages


def seasons():
    """The rows of seasons.tsv: {"7b": (shows, posted, videos, width)}."""
    lines = (HERE / "seasons.tsv").read_text(encoding="utf-8").splitlines()[1:]
    return {name: tuple(rest) for name, *rest in (line.split("\t") for line in lines)}


def season(name, rows):
    shows, posted, videos, width = rows[name]
    n = int(re.match(r"\d+", name)[0])
    if n < 23 or not posted.endswith("2016"):
        posted = posted.removesuffix(" 2015") + (" 2015" if n < 23 else " 2016")
    text = f"Season {name} of the original series: {videos} short videos of one color each, posted on {posted} on the first channel. Laid out in the order of posting, with one pixel for each video, the colors show this: {shows[0].lower() + shows[1:]}."
    if name in ("5", "7b", "17"):
        text += " They likely hold a picture, of which only large areas of color are reliable."
    elif name in ("4", "16"):
        text += " Whether they hold a picture is open."
    elif "?" in width:
        text += " The row length was estimated by eye and is not confirmed."
    elif "stated" in width:
        text += " The row length was probably given by the channel itself."
    where = {"7a": "season-7", "7b": "season-7", "16": "season-16", "17": "season-17", "4": "original-series-seasons#straightened", "5": "season-5"}
    return where.get(name, "original-series-seasons#season-table"), text


def describe(pages, about):
    """{key: (page#section, text)} for every item, and what the tools hold: [(tool, key, title, address)]."""
    own = yaml.safe_load((HERE / "descriptions.yaml").read_text(encoding="utf-8"))
    split = lambda t: tuple(x.strip() for x in t.split(" | ", 1))
    manifest, shapes = (json.loads((HERE / "web" / n).read_text(encoding="utf-8")) for n in ("manifest.json", "3d.json"))
    rows, said, held = seasons(), {}, []
    titles = {f'{v["coll"]}/{v["slug"]}': v for v in manifest["videos"]}
    together = {}
    for k in titles:
        together.setdefault(about.get(k, [""])[0], []).append(k)

    def video(k):
        page = about.get(k, [None])[0]
        if not page:
            return None
        slug, v = page.removeprefix("/wiki/"), titles[k]
        n = len(together[page])
        before = ("This is one of the numbered videos of the second channel. " if slug == PAGE["numbered"] else f"This video is part of the series {plain(pages[slug]['title'])}. ") if v["coll"] != "one-offs" else f"This is one of {n} videos described together. " if n > 1 else ""
        return slug, before + f"={slug}" + (f" {DOUBT}" if "disputed" in (v.get("group") or "") else "")

    def joined(k, n):
        slug = PAGE.get(k, k)
        return (slug, f"All {n} {'numbered videos' if k == 'numbered' else 'videos of the series ' + plain(pages[slug]['title'])} joined. ={slug}") if slug in pages else None

    def picture(slug, label):
        text = f"A flat picture made by members of the community that studies the videos, with the label “{label}”. Each of its pixels is one point here."
        if "exchanged" in label:
            text += " Because red and blue are exchanged in it, its points do not lie where those of the original colors do."
        return slug, f"{text} It was made from {plain(pages[slug]['title'])}. ={slug}"

    credits, block = {}, None   # which page a community picture belongs to, and its label
    for page, who, name, label in re.findall(r'^([\w-]+):$|^  - "\w+ \| (\w+) \| ([^|]+?) \| ([^|"]+?)(?: \||")', (ROOT / "wiki/gallery.yaml").read_text(encoding="utf-8"), re.M):
        if page:
            block = page
        elif who == "community":
            credits.setdefault("picture/" + re.sub(r"[^a-z0-9]+", "-", name.rsplit(".", 1)[0].lower()).strip("-"), (block, label))

    def spoken(k):
        if k in CHOSEN:
            return "letters", f"The characters said in the clips of {k.upper()}, one square for each clip, in the order of the numbers. The brightness of a square stands for the letter or digit, and dark red means that no single character is known. {CHOSEN[k]}"
        what = "all 26 parts of the original series" if k == "unnamed" else f"season {k.removeprefix('season-')} of the original series"
        return "letters", f"The characters said in {what}, one square for each video, in the order of posting. The original series consists of short numbered videos on the first channel. The brightness of a square stands for the letter or digit, and dark red means that no single character is known. {CHOSEN['brill']}"

    def find(k, n=0):
        kind, _, name = k.partition("/")
        if k in own["items"]:
            return split(own["items"][k])
        if k in titles:
            return video(k)
        if kind == "all" or not name:
            return joined(name or k, n)
        if kind == "clips" and name.startswith("season-"):
            s = name.removeprefix("season-")
            if s == "7":
                return "season-7", "Season 7 of the original series, short numbered videos of one color each on the first channel. =season-7"
            return season(s, rows) if s in rows else None
        if kind == "clips":
            return (name, f"={name}") if name in pages else None
        if kind == "spoken":
            return spoken(name)
        if kind == "picture":
            return picture(*credits[k]) if k in credits and credits[k][0] in pages else None

    for v in manifest["videos"]:
        k = f'{v["coll"]}/{v["slug"]}'
        held.append(("player", k, v["title"], f"/viewer#{k}"))
        if v.get("pixels"):
            held.append(("composite maker", k, v["title"], f"/viewer#composites/{k}"))
        said[k] = find(k)
    for s in manifest["series"]:
        held.append(("composite maker", s["coll"], s["coll"].upper() + ", joined", f'/viewer#composites/{s["coll"]}'))
        said[s["coll"]] = find(s["coll"], sum(v["coll"] == s["coll"] for v in manifest["videos"]))
    for kind, name in (("columns", "name"), ("spoken", "key"), ("clips", "key")):
        for s in manifest[kind]:
            k = s[name] if "/" in s[name] else f"{kind}/{s[name]}"
            held.append(("composite maker", k, s.get("title") or k, f"/viewer#composites/{k}"))
            said[k] = find(k)
    for i in shapes:
        held.append(("3D viewer", i["key"], i["title"], f'/3d#{i["key"]}'))
        said.setdefault(i["key"], find(i["key"], len(i.get("of", []))))
    for k in own["items"]:
        if k not in said:
            print("not used anymore, in descriptions.yaml:", k)
    return {k: split(t) for k, t in own["tools"].items()}, {k: v for k, v in said.items() if v}, held


def full(text, pages):
    return re.sub(r"=([a-z0-9-]+)", lambda m: plain(pages[m[1]].get("summary", "")), text)


def wiki_tools(site):
    """The tools that are pages: (tool, address, description, whether it links to an explanation, what is lacking)."""
    out = []
    def look(tool, url, f):
        text = f.read_text(encoding="utf-8") if f.exists() else ""
        lead = re.search(r'<p class="lead">(.*?)</p>', text, re.S)
        lead = html.unescape(re.sub(r"<[^>]+>", "", lead[1])) if lead else ""
        links = len(re.findall(r'href="/wiki/[a-z]', text.split("<main", 1)[-1]))
        out.append((tool, url, lead, "yes" if links else "", "" if lead and links else "text" if links else "link"))
    for slug in TOOLS:
        look("wiki page with a tool", f"/wiki/{slug}", site / f"{slug}.html")
    look("page finder", "/wiki/all", site / "all.html")
    look("activity", "/wiki/activity", site / "activity.html")
    for f in sorted(f for f in (site / "tag").glob("*.html") if "<title>Moved: " not in f.read_text(encoding="utf-8")):
        if 'http-equiv="refresh"' in f.read_text(encoding="utf-8"):   # the former name of a tag, which leads on
            continue
        look("tag", f"/wiki/tag/{f.stem}", f)
        if "when this holds" not in out[-1][2]:
            out[-1] = (*out[-1][:4], "meaning of the tag")
    return out


def make(about=None, write=True, site=SITE):
    """Returns the faults, as lines for the build's list of problems."""
    pages, about = load_pages(), about or json.loads((site / "about.json").read_text(encoding="utf-8"))
    tools, said, held = describe(pages, about)
    faults, lines, ids = [], [], {}

    def section(where):
        slug, _, part = where.partition("#")
        if slug not in pages:
            return f"page {slug} does not exist"
        f = site / f"{slug}.html"
        if part and f.exists():
            ids.setdefault(slug, set(re.findall(r'\bid="([^"]+)"', f.read_text(encoding="utf-8"))))
            if part not in ids[slug]:
                return f"section {where} does not exist"
        return ""

    for tool, key, title, url in held:
        where, text = said.get(key, ("", ""))
        lacks = "text and link" if not where else section(where)
        text = full(text, pages)
        if where and len(text) < 40:
            lacks = "text"
        if lacks:
            faults.append(f"{tool}: {key} ({title}) lacks {lacks}")
        lines.append((tool, key, url, text, f"/wiki/{where}" if where else "", lacks))
    for name, (where, text) in tools.items():
        if lacks := section(where):
            faults.append(f"{name}: {lacks}")
        lines.append((name, "the tool itself", {"player": "/viewer", "composites": "/viewer#composites", "3d": "/3d"}[name], text, f"/wiki/{where}", lacks))
    for tool, url, text, link, lacks in wiki_tools(site):
        lines.append((tool, url.rsplit("/", 1)[-1], url, text, url if link else "", lacks))
        if lacks:
            faults.append(f"{tool}: {url} lacks {lacks}")
    if write:
        item = lambda where, text: [text, f"/wiki/{where}", plain(pages[where.split("#")[0]]["title"])]
        used = sorted({s for _, t in said.values() for s in re.findall(r"=([a-z0-9-]+)", t)})
        data = dict(tools={k: item(*v) for k, v in tools.items()}, pages={s: plain(pages[s].get("summary", "")) for s in used}, items={k: item(*v) for k, v in said.items()})
        (HERE / "web/descriptions.json").write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
        OUT.parent.mkdir(exist_ok=True)
        with OUT.open("w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(["tool", "item", "address", "description", "page", "lacks"])
            w.writerows(lines)
    good = lambda i: sum(bool(x[i]) for x in lines)
    print(f"{len(lines)} items: {good(3)} with a description, {good(4)} with a link, {sum(not x[3] and not x[4] for x in lines)} with neither, {good(5)} with something lacking")
    return faults


if __name__ == "__main__":
    found = make(write="--check" not in sys.argv)
    for x in found:
        print("LACKS", x)
    sys.exit(bool(found))
