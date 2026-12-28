#!/usr/bin/env python3
"""Builds the wiki without the videos, or with a part of them: ./setup.sh --wiki and tools/get_videos.py --derive run this.

    python3 wiki/text_only.py

The pages have their text, tables, saved pictures, evidence and search. Where a page shows a video, a
composite, or a picture from the community's wiki, one line says that it is not here. tools/get_videos.py fetches them. In
place of the player, the composite maker and the 3D viewer stands a page that says the same. Once viewer/build.py has listed
some videos, these are shown, on the pages and in the three viewers.
Where all videos are here and listed, this program refuses to run, so that it never replaces the full website."""
import contextlib
import fcntl
import io
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
LISTS = {"viewer/web/manifest.json": {"videos": [], "series": [], "clips": [], "spoken": [], "cols": 1, "sprite": ""}, "viewer/routes.json": []}
NOTE = '\n<p class="note">Not shown here: {what}, which is not part of the repository.{how}</p>\n'
HOW = (' <code>./setup.sh --videos</code> fetches all videos, 12.4 GB, and '
        '<code>python3 tools/get_videos.py --derive</code> then prepares them in about six hours. The smaller choice is one series or video: '
        '<code>./setup.sh --videos stem</code>, 73 MB, and the same second command, which then takes about ten minutes.')   # said once on a page
WHAT = {"image": "a picture", "video": "a video", "composite": "a composite", "cloud": "a 3D shape", "sound": "a sound", "gallery": "the gallery",
        "sounds": "the sound viewer", "timeline": "the timeline", "wall": "the wall of clips", "videos": "the table of videos"}


def main():
    listed = ROOT / "viewer/web/manifest.json"
    some = listed.exists() and bool(json.loads(listed.read_text(encoding="utf-8")).get("videos"))   # a part of the videos is listed
    sys.path[:0] = [str(HERE), str(ROOT / "viewer"), str(ROOT / "tools")]
    if some:
        import get_videos
        if not get_videos.partial(get_videos.lacking()):
            sys.exit("All videos are here. python3 wiki/build.py builds the full website.")
    else:
        for place, empty in LISTS.items():
            (ROOT / place).write_text(json.dumps(empty), encoding="utf-8")
    import addresses
    import build
    import descriptions
    routes, web = addresses.load(without="/wiki"), ROOT / "viewer/web"
    there = {r["url"] for r in routes}
    for name, kind in (("cloud.js", "text/javascript"), ("shared.js", "text/javascript"), ("shared.css", "text/css"), ("descriptions.json", "application/json")):
        if f"/3d/{name}" not in there:
            addresses.add(routes, web / name, f"/3d/{name}", f"{kind}; charset=utf-8")   # the 3D shapes on pages of the wiki need these
    for tool in {"/3d"} - there | (set() if some else {"/viewer"}):
        addresses.add(routes, HERE / "assets/no-videos.html", tool, "text/html; charset=utf-8")
    addresses.save(routes)
    widgets = build.widgets

    def fits(line):
        """Whether this line of a page can be shown without the videos."""
        before = len(build.problems)
        try:
            shown = widgets(line, "one line")
            there = not line.startswith("::cloud") or all(a in build.sent() for a in re.findall(r'data-src="([^"?]+)', shown))
            return there and len(build.problems) == before
        except (KeyError, IndexError, OSError, StopIteration, ValueError):
            return False
        finally:
            del build.problems[before:]

    def without_videos(text, here):
        lines, how = text.split("\n"), HOW
        for k, line in enumerate(lines):
            if not line.startswith("::") or fits(line):
                continue
            if fits(plain := line.partition(" | 3D: ")[0]):   # a picture that is here, without its button for the 3D shape
                lines[k] = plain
            else:
                kind = line[2:].split()[0]
                lines[k] = NOTE.format(what=WHAT.get(kind, "a part of this page"), how=how)
                how = ""
                if kind == "gallery":
                    (build.SITE / "gallery.json").write_text("[]")   # the build reads it to check the links to the gallery
        return widgets("\n".join(lines), here)

    build.widgets = without_videos
    descriptions.make = lambda *_: []   # the texts of the player are in the repository; they were made with all videos
    with open(HERE / ".build.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        said = io.StringIO()
        with contextlib.redirect_stdout(said):   # its remarks are about the missing videos
            build.main()
    (HERE / "_thumbs/clips.list").unlink(missing_ok=True)   # incomplete: tools/get_videos.py --derive makes it from the videos
    print(next(line for line in said.getvalue().splitlines() if " pages, " in line))


if __name__ == "__main__":
    main()
