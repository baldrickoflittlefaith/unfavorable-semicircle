"""Saves any 3D drawing for the viewer on the wiki and at /3d. For 3D things that are not a plain 3D composite.
    import sys; sys.path.insert(0, "tools"); from model import save, points, lines
    save("analysis/x/thing.model.json", "Title", [points("Ball", P, "#338ced"), lines("Edges", L, "#ffffff"), points("Dots", P, tints=RGB, size=2, hidden=True)], labels=[((x, y, z), "word")], span=255)
P: N x 3 places, from 0 to span. L: 2N x 3, the two ends of each line in turn. tints: N x 3 colors, 0 to 255. Each part gets a button that shows or hides it.
Filled faces: faces("Skin", P, F, "#338ced", number=N). F: M x 4 (or 3) numbers of corners in P, drawn filled and shaded; the corners can still be shown as points. number: the place of each
face in the list, from 0 and rising, if there is one; save(..., sent=dict(key="one-offs/x", frames=6)) says which video sent them and how many frames each took, so that the viewer can play them.
titles=True puts the middle of each label at its place, for the names of parts that stand apart; otherwise a label begins beside its place.
Then run viewer/clouds.py and wiki/build.py, and write  ::cloud models/thing@turn | caption  on a page."""
import base64, json
from pathlib import Path
import numpy as np

def _part(kind, name, P, colour, tints, size, hidden):
    b = lambda a: base64.b64encode(a.tobytes()).decode(); part = dict(name=name, P=np.asarray(P, float), kind=kind, colour=colour or "#f3f3f1", size=size, hidden=hidden)
    if tints is not None: part["tints"] = b(np.asarray(tints).round().clip(0, 255).astype(np.uint8))
    return part
def points(name, P, colour=None, tints=None, size=1, hidden=False): return _part("points", name, P, colour, tints, size, hidden)
def lines(name, L, colour=None, tints=None, hidden=False): return _part("lines", name, L, colour, tints, 1, hidden)
def faces(name, P, F, colour=None, number=None, size=.7, hidden=False):
    F = np.asarray(F); F = np.c_[F, F[:, 2]] if F.shape[1] == 3 else F; assert F.max() < len(P) <= 65536, "at most 65,536 corners in one part"; number = np.arange(len(F)) if number is None else np.asarray(number); assert (np.diff(number) > 0).all()
    b = lambda a, t: base64.b64encode(a.astype(t).tobytes()).decode(); return _part("points", name, P, colour, None, size, hidden) | dict(faces=b(F, "<u2"), number=b(number, "<u4"))
def loop(corners):
    """The corners of a closed outline, as line ends"""
    c = np.asarray(corners, float); return np.stack([c, np.roll(c, -1, 0)], 1).reshape(-1, 3)
def save(path, title, parts, labels=(), box=True, span=255, about="", sent=None, titles=False):
    out = []
    for p in parts:
        P = p.pop("P"); assert np.isfinite(P).all() and P.min() >= 0 and P.max() <= span, (p["name"], P.min(), P.max()); kind = p.pop("kind")
        out.append(dict(p, **{kind: base64.b64encode((P / span * 65535).round().astype("<u2").tobytes()).decode()}))
    Path(path).write_text(json.dumps(dict(title=title, about=about, box=bool(box), parts=out, labels=[dict(at=[float(v) / span for v in at], text=t, **({"part": k[0]} if k else {}), **({"mid": 1} if titles else {})) for at, t, *k in labels], **(dict(sent=sent) if sent else {})), separators=(",", ":")))
    print(path, sum(len(p.get("points", "")) // 8 for p in out), "points,", Path(path).stat().st_size // 1000, "KB")
