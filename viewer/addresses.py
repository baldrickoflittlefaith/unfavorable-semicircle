"""The list of addresses that the server answers, viewer/routes.json: url, file, type, and a tag made of the file's bytes.

Each step of rebuild.sh removes its own addresses from the list and adds them anew. An address on a page carries the tag (?v=...), so that a browser
can keep a file for good and still asks again after a change.
"""
import hashlib, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
FILE = HERE / "routes.json"
BYTES = "application/octet-stream"


def tag(path):
    with open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()[:16]


def load(without=None):
    """The list, without the addresses that begin so: those that the calling step makes."""
    return [r for r in json.loads(FILE.read_text()) if not (without and r["url"].startswith(without))]


def add(routes, path, url, mime=BYTES):
    """Adds a file to the list and returns its address with the tag."""
    t = tag(path)
    routes.append(dict(url=url, path=str(path.relative_to(ROOT)), mime=mime, tag=t))
    return f"{url}?v={t}"


def save(routes):
    dump(FILE, routes)


def dump(path, data):
    """Writes JSON beside the file first, so that a step that is stopped never leaves half a file."""
    new = path.with_suffix(".new")
    new.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    new.replace(path)
