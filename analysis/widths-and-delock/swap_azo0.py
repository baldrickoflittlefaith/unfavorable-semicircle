"""Re-index only AZO 0 in the viewer, instead of rebuilding every video. Run from the project folder, then viewer/composites.py --ready and the rest of rebuild.sh."""
import sys, json, tempfile, shutil; sys.path.insert(0, "viewer")
from pathlib import Path
import build as B
items = list(B.catalog()); i, x = next((i, x) for i, x in enumerate(items) if x["slug"] == "azo-0")
with tempfile.TemporaryDirectory() as t: page, routes = B.process((i, x, t))
m = json.loads((B.HERE / "web/manifest.json").read_text()); r = json.loads((B.HERE / "routes.json").read_text())
k = next(k for k, v in enumerate(m["videos"]) if v["slug"] == "azo-0"); assert k == i, (k, i); m["videos"][k] = page
r = [q for q in r if not q["url"].startswith("/v/one-offs/azo-0")] + routes
shutil.copy("analysis/widths-and-delock/data/azo-0-live.rgb", "viewer/composites/one-offs/azo-0.rgb")
(B.HERE / "web/manifest.json").write_text(json.dumps(m, ensure_ascii=False, indent=1)); (B.HERE / "routes.json").write_text(json.dumps(r, ensure_ascii=False, indent=1)); print(page)
