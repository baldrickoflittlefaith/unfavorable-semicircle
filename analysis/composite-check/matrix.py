"""Part G of CHECKS.txt: does the colour label of each video file fit its colours, and which rule did viewer/composites/ use?
OMP_NUM_THREADS=1 nice PY -B analysis/composite-check/matrix.py > analysis/composite-check/matrix.txt      (project folder)  Writes matrix.tsv. MOTH: first 100,000 frames of each video."""
import csv, json, subprocess, sys
import numpy as np
m = json.load(open("viewer/web/manifest.json")); path = {r["url"]: r["path"] for r in json.load(open("viewer/routes.json"))}
KR = {"601": (.299, .114), "709": (.2126, .0722)}
def rgb(y, u, v, kr, kb):
    y = (y - 16) * 255 / 219; u = (u - 128) * 255 / 224; v = (v - 128) * 255 / 224; r = y + 2 * (1 - kr) * v; b = y + 2 * (1 - kb) * u; return np.stack([r, (y - kr * r - kb * b) / (1 - kr - kb), b], 1)
out = csv.writer(open("analysis/composite-check/matrix.tsv", "w"), delimiter="\t"); out.writerow("video frames codec matrix range outside601 outside709 farthest601 farthest709 strong fits used off601 off709 apart_mean apart_most verdict file".split())
for v in m["videos"]:
    k = f"{v['coll']}/{v['slug']}"; src = path[v["src"]["original"].split("?")[0]]
    i = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=codec_name,width,height,color_space,color_range,pix_fmt", "-of", "json", src], capture_output=True, check=True).stdout)["streams"][0]
    w, h = i["width"], i["height"]; c = (w + 1) // 2 * ((h + 1) // 2); n = w * h + 2 * c; lim = ["-frames:v", "100000"] if v["slug"].startswith("moth-") else []; L = []
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", src, "-map", "0:v:0", "-fps_mode", "passthrough", *lim, "-pix_fmt", "yuv420p", "-f", "rawvideo", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    while b := p.stdout.read(n * max(1, 4000000 // n)):
        a = np.frombuffer(b[:len(b) // n * n], np.uint8).reshape(-1, n); L.append(np.stack([a[:, :w * h].mean(1), a[:, w * h:w * h + c].mean(1), a[:, w * h + c:].mean(1)], 1).astype(np.float32))
    assert p.wait() == 0; y, u, r = np.concatenate(L).T; t = np.fromfile(f"viewer/composites/{k}.rgb", np.uint8).reshape(-1, 3).astype(np.float32); q = min(len(t), len(y)); A = {z: rgb(y, u, r, *KR[z])[:q] for z in KR}
    far = {z: np.maximum(-A[z], A[z] - 255).max(1) for z in KR}; o = {z: float((far[z] > 10).mean()) for z in KR}; B = {z: np.clip(A[z], 0, 255) for z in KR}; off = {z: float(np.abs(B[z] - t[:q]).mean()) for z in KR}; d = np.abs(B["601"] - B["709"])
    fits = "601" if o["709"] >= .001 and o["709"] >= 10 * o["601"] else "709" if o["601"] >= .001 and o["601"] >= 10 * o["709"] else "cannot tell"
    used = min(off, key=off.get) if abs(off["601"] - off["709"]) > .5 else "either"; label = i.get("color_space", "none")
    verdict = "REMAKE" if fits != "cannot tell" and used not in ("either", fits) else "open: labelled 709, cannot tell" if fits == "cannot tell" and used == "709" else "fine" if fits != "cannot tell" else "cannot tell, read as 601" if used == "601" else "makes no difference"
    out.writerow([k, len(y), i["codec_name"], label, i.get("color_range", "none"), f"{o['601']:.5f}", f"{o['709']:.5f}", f"{far['601'].max():.1f}", f"{far['709'].max():.1f}", f"{float((np.maximum(abs(u - 128), abs(r - 128)) > 40).mean()):.4f}", fits, used, f"{off['601']:.2f}", f"{off['709']:.2f}", f"{float(d.mean()):.2f}", f"{float(d.max()):.1f}", verdict, src])
    print(f"{k}: {len(y)} frames (viewer {len(t)}), {i['codec_name']}, label {label}/{i.get('color_range', 'none')}; outside by 601 {o['601']:.3%} (farthest {far['601'].max():.0f}), by 709 {o['709']:.3%} ({far['709'].max():.0f}); viewer's file against 601 {off['601']:.2f}, 709 {off['709']:.2f}; the two rules differ by {d.mean():.2f} on average, {d.max():.0f} at most -> {verdict}", flush=True)
