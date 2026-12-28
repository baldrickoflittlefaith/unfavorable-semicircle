"""The same search in the short clips of the Twitter series, laid end to end, 800 at a time.   python3 clips.py CRIMP TWITTERFOLDER OUTFOLDER
A hit is given as clip and frame. A gray frame between two clips keeps them apart."""
import json, sys
from pathlib import Path
import numpy as np
from flicker import Search, cells, frames, search, template

s = Search(template(sys.argv[1])); out = Path(sys.argv[3]); out.mkdir(exist_ok=True)
for folder in sorted(Path(sys.argv[2]).glob("*series")):
    names = sorted(folder.glob("*.mp4"))
    for part in range(0, len(names), 800):
        o = out / f"{folder.name.split(' series')[0].replace(' ', '-')}-{part}.json"
        if o.exists(): continue
        starts, bad = [], []

        def blocks():
            n = 0; pile = []
            for p in names[part:part + 800]:
                try: f = np.concatenate([cells(b, 50) for b in frames(str(p), 50)])
                except (RuntimeError, ValueError): bad.append(p.stem); continue
                starts.append((n, p.stem)); pile += [f, np.full((1, 675), 128, "f4")]; n += len(f) + 1
                if sum(map(len, pile)) > 8000: yield np.concatenate(pile); pile = []
            if pile: yield np.concatenate(pile)

        d = search(s, blocks(), True, part); at = np.array([a for a, _ in starts])
        for test in d["best"].values():
            for hits in test.values():
                for h in hits: i = int(np.searchsorted(at, h[1], "right")) - 1; h.append(f"{starts[i][1]} frame {h[1] - at[i]}")
        d.update(video=o.stem, collection="twitter", clips=len(starts), unread=bad); o.write_text(json.dumps(d)); print(o.stem, d["frames"], len(bad), flush=True)
