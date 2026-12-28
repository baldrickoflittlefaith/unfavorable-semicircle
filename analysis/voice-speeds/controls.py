"""The five soundtracks in which the voice is known, searched by search.py's own code at the speeds within 2% of normal.  controls.py OUTFOLDER"""
import math, sys
import search
from voice import ROOT, SPEEDS

names = ("REDLOC-", "♐LOCK-", "♐DELOCK-", "♐MAX_TEND", "♐BRILL 49999"); out = ROOT / sys.argv[1]; out.mkdir(exist_ok=True)
lines = [l for l in (ROOT / "analysis/voice-speeds/order.txt").read_text().splitlines() if l.split(" ", 2)[2].startswith(names)]
(out / "list.txt").write_text("\n".join(lines)); search.SPEEDS = [v if abs(math.log(v)) < .0205 else None for v in SPEEDS]
sys.argv = ["", "cpu", str(out / "list.txt"), str(out)]; search.main()
