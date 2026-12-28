"""Make the exact picture set used by the sharing tests: the gallery without RELOCK, BRILL and NIL (copies of others), plus
BROTHER at 511 wide and HARVEST's second layer.
python3 -I analysis/log-checks/gallery2.py gallery.npz brother23.rgb OUT.npz      brother23.rgb comes from pictures-study/unrate.py"""
import sys
from pathlib import Path
A = Path(__file__).resolve().parents[1] / "pictures-study"; sys.path.insert(0, str(A)); sys.dont_write_bytecode = True
from pic import *
g = dict(np.load(sys.argv[1])); p = load([sys.argv[2]])
g["BROTHER-511"] = np.clip(wrap(p, 511, 150, 512), 0, 255).astype(np.uint8)
g["HARVEST-layer2"] = np.clip(np.asarray(Image.fromarray(np.load(A / "harvest-layer2.npy").astype(np.uint8)).resize((400, 322), Image.NEAREST)), 0, 255)
for k in ("RELOCK", "BRILL", "NIL"): g.pop(k)
np.savez_compressed(sys.argv[3], **g); print(len(g), "pictures")
