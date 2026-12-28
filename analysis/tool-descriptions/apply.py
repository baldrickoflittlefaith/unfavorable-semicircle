#!/usr/bin/env python3
"""Exact replacements for files that another agent held when the descriptions were written.
python3 analysis/tool-descriptions/apply.py          checks that every old text stands exactly once in its file
python3 analysis/tool-descriptions/apply.py --write  applies those of the files named after it, or of all
"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
INDEX, BUILD, SERVER = "viewer/web/index.html", "wiki/build.py", "viewer/main.go"
CHANGES = [
(INDEX, '''<link id="aboutlist" rel="preload" as="fetch" crossorigin href="/wiki/about.json">
''', '''<link id="saidlist" rel="preload" as="fetch" crossorigin href="/3d/descriptions.json">
<link id="aboutlist" rel="preload" as="fetch" crossorigin href="/wiki/about.json">
'''),
(INDEX, '''#what{display:none}#labhead{''', '''.said{font-size:15px;line-height:1.45;max-width:100ch;margin:0 0 6px}.said summary,#lab .said summary{display:list-item;list-style-position:outside;margin-left:18px;min-height:44px;padding:8px 0;cursor:pointer;font-size:15px}.said summary::before,#lab .said summary::before{content:none!important}.said:not([open]) summary span{display:-webkit-inline-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden;vertical-align:top}.said p{margin:0 0 8px 18px}.said a{display:inline-flex;align-items:center;min-height:32px}
#what{display:none}#labhead{'''),
(INDEX, '''  <div class="deck">
''', '''  <div class="deck">
  <details class="said" id="said" hidden></details>
'''),
(INDEX, '''<a href="/wiki/composites">How composites work</a></p></header>
''', '''<a href="/wiki/composites">How composites work</a></p></header>
  <details class="said" id="saidlab" hidden></details>
'''),
(INDEX, '''// Which wiki page describes each video, made by wiki/build.py. The player works without it.
''', '''// What each item is, for a reader who knows nothing of the subject, made by viewer/descriptions.py: the first sentence, and the rest folded on a small screen.
let said = { items: {}, tools: {}, pages: {} };
$('said').open = $('saidlab').open = innerWidth > 900;
function sayWhat(box, key, tool) {
  const [words, url, title] = said.items[key] ?? []; box.hidden = !words; if (!words) return;
  const sign = s => s.replace(/♐(?!\\uFE0E)/g, '♐\\uFE0E'), all = sign(words.replace(/=([a-z0-9-]+)/g, (_, page) => said.pages[page]));
  const end = [...all.matchAll(/[.?]["”]?(?= [^a-z])/g)].map(m => m.index + m[0].length).find(n => n > 60) ?? all.length, [how, where, name] = said.tools[tool] ?? [];
  box.replaceChildren(el('summary', {}, el('span', { textContent: all.slice(0, end) })), el('p', {}, all.slice(end).trim(), ' ', el('a', { href: url, textContent: `More on the page “${sign(title)}”` })),
    ...how ? [el('p', { className: 'dim' }, how, ' ', el('a', { href: where, textContent: `How it works: the page “${name}”` }))] : []);
}
const sayVideo = () => current && sayWhat($('said'), `${current.coll}/${current.slug}`, 'player');
fetch($('saidlist').href).then(r => r.ok ? r.json() : Promise.reject()).then(s => { said = s; sayVideo(); aboutLab(); }).catch(() => {});
// Which wiki page describes each video, made by wiki/build.py. The player works without it.
'''),
(INDEX, '''const aboutLab = () => { const page = source && about[source.key]; $('read-about').hidden = !page; if (page) $('read-about').href = page[0]; };
''', '''const aboutLab = () => { const page = source && (said.items[source.key]?.[1] ?? about[source.key]?.[0]); $('read-about').hidden = !page; if (page) $('read-about').href = page; if (source) sayWhat($('saidlab'), source.key, 'composites'); };
'''),
(INDEX, '''  $('note').replaceChildren(...describe(x)); $('keys')''', '''  sayVideo(); $('note').replaceChildren(...describe(x)); $('keys')'''),
(BUILD, '''    publish("/wiki/about.json", SITE / "about.json", "application/json")
''', '''    publish("/wiki/about.json", SITE / "about.json", "application/json")
    sys.path.append(str(ROOT / "viewer"))   # the texts of the player, the composite maker and the 3D viewer come from the summaries of the pages
    import descriptions
    problems.extend(f"no description: {x}" for x in descriptions.make(about_, "--check" not in sys.argv, SITE))
'''),
(BUILD, '''def tag_pages():
    """/wiki/tag/NAME for every tag in use: its pages, section by section."""
''', '''def tag_pages():
    """/wiki/tag/NAME for every tag in use: what the tag means, by the table in STYLE.md, and its pages, section by section."""
    rule = {t.strip(): re.sub(r"\\[\\[(?:[^]|]*\\|)?([^]]*)\\]\\]", r"\\1", m).strip() for names, m in re.findall(r"^\\| ([^|]+) \\| ((?:\\[\\[[^]]*\\]\\]|[^|])+) \\|$", (HERE / "STYLE.md").read_text(encoding="utf-8"), re.M) for t in names.split(",")}
'''),
(BUILD, '''<p class="lead">{len(found)} page{"s" * (len(found) > 1)} with this tag. A page has it only when it gives the evidence, so some may be missing.</p>''',
'''<p class="lead">{len(found)} page{"s" * (len(found) > 1)} with this tag. {f"It is given to a page when this holds: {esc(rule[t][0].lower() + rule[t][1:])}. " if t in rule else ""}A page has it only when it gives the evidence, so some may be missing.</p>'''),
(BUILD, '''    activity()
    # What the player''', '''    activity()
    # Sent by the server for an address that does not exist (viewer/main.go). Its links work from any address.
    write("/wiki/not-found", frame("Address not found", '<article><h1>Address not found</h1><p class="lead">Nothing is kept at this address. This site describes Unfavorable Semicircle, a group of accounts that posted about 182,000 unexplained videos, mostly from 2015 to 2017.</p>'
          '<p>The page may have moved or been renamed. The search above covers every page, and <a href="/wiki/all">Find a page</a> lists them all. <a href="/wiki/what-is-this">The introduction</a> explains the subject, and <a href="/wiki/tools">Tools</a> describes the player, the composite maker and the other viewers.</p></article>'))
    # What the player'''),
# Needs a new server: go build and a restart, as in rebuild.sh.
(SERVER, '''	if f == nil {
		http.NotFound(w, r)
		return
	}
''', '''	if f == nil {
		// Someone who follows a wrong link gets a page with a way on; a program gets the plain line.
		if page := (*s.files.Load())["/wiki/not-found"]; page != nil && strings.Contains(r.Header.Get("Accept"), "text/html") {
			if body, err := os.ReadFile(page.Path); err == nil {
				w.Header().Set("Content-Type", page.Mime)
				w.Header().Set("Content-Security-Policy", wikiPolicy)
				w.Header().Set("X-Content-Type-Options", "nosniff")
				w.WriteHeader(http.StatusNotFound)
				w.Write(body)
				return
			}
		}
		http.NotFound(w, r)
		return
	}
'''),
]
if __name__ == "__main__":
    only = [a for a in sys.argv[1:] if a != "--write"]
    bad = 0
    for name in dict.fromkeys(n for n, _, _ in CHANGES):
        if only and name not in only:
            continue
        text = (ROOT / name).read_text(encoding="utf-8")
        for n, old, new in CHANGES:
            if n != name:
                continue
            found = text.count(old)
            if found != 1:
                print(f"{name}: found {found} times instead of once: {old[:70]!r}"); bad += 1
            text = text.replace(old, new)
        if "--write" in sys.argv and not bad:
            (ROOT / name).write_text(text, encoding="utf-8"); print(name, "changed")
    print("nothing written" if bad else "every old text stands exactly once" if "--write" not in sys.argv else "done")
    sys.exit(bool(bad))
