#!/usr/bin/env python3
"""Record exactly which files a test used, so it can be repeated.

    python3 tools/inputs.py NAME LIST...     save analysis/inputs/NAME.tsv from text files that name the inputs (any column)
    python3 tools/inputs.py --check NAME     say whether the same files are still here, unchanged

Each row is: path in the project, size in bytes, first 16 letters of the SHA-256 of its first and last megabyte.
Give the saved file in the test's entry on the wiki page "Test log".
"""
import hashlib, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEPT = ROOT / "analysis/inputs"


def mark(p):
    size = p.stat().st_size
    with open(p, "rb") as f:
        h = hashlib.sha256(f.read(1 << 20))
        f.seek(max(0, size - (1 << 20)))
        h.update(f.read())
    return size, h.hexdigest()[:16]


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    if sys.argv[1] == "--check":
        rows = [r.split("\t") for r in (KEPT / f"{sys.argv[2]}.tsv").read_text(encoding="utf-8").splitlines()[1:]]
        bad = [r[0] for r in rows if not (ROOT / r[0]).is_file() or mark(ROOT / r[0]) != (int(r[1]), r[2])]
        print(f"{len(rows) - len(bad)} of {len(rows)} files present and unchanged", *bad, sep="\n  ")
        return bool(bad)
    found = {}
    for source in sys.argv[2:]:
        for line in Path(source).read_text(encoding="utf-8", errors="replace").splitlines():
            for cell in line.split("\t"):
                p = Path(cell.strip()) if cell.strip() else None
                if p and "/" in cell and (p if p.is_absolute() else ROOT / p).is_file():
                    found[(p if p.is_absolute() else ROOT / p).absolute()] = 1
    KEPT.mkdir(exist_ok=True)
    with open(KEPT / f"{sys.argv[1]}.tsv", "w", encoding="utf-8") as out:
        print("path", "bytes", "mark", sep="\t", file=out)
        for p in sorted(found):
            inside = p.is_relative_to(ROOT)
            print(p.relative_to(ROOT) if inside else p, *mark(p), sep="\t", file=out)
            if not inside:
                print("OUTSIDE THE PROJECT", p, file=sys.stderr)
    print(len(found), "files listed in", (KEPT / f"{sys.argv[1]}.tsv").relative_to(ROOT))


if __name__ == "__main__":
    sys.exit(main())
