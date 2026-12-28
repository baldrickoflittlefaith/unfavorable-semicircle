"""Length of every long video held: seconds, cut off to whole seconds, rounded, and the page's figure.
    nice python3 analysis/joining/lengths.py > analysis/joining/lengths.txt
video: from the picture stream (packets' last time plus one frame where the stream gives no duration); file: the container's duration."""
import json, re, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; seen = {}
for r in json.load(open(R / "viewer/routes.json")):
    m = re.fullmatch(r"/v/(one-offs|series|brother|belt|brine)/(.+)\.(webm|mp4|mkv)", r["url"])
    if m and not r["path"].startswith("viewer/mp4"): seen.setdefault(f"{m[1]}/{m[2]}", r["path"])
page = {}
for p in (R / "wiki/pages").rglob("*.md"):
    m = re.search(r'^length: *"?([^"\n]*)', p.read_text(), re.M)
    if m: page[p.stem] = m[1]
def hms(s): s = int(s); return f"{s//3600}:{s//60%60:02}:{s%60:02}" if s >= 3600 else f"{s//60}:{s%60:02}"
print("video\tseconds\tcut off\trounded\tframes a second\tpage's figure")
for k, f in sorted(seen.items()):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,duration,avg_frame_rate:stream_tags=DURATION", "-of", "json", str(R / f)], capture_output=True, text=True).stdout)
    d = float(j["format"]["duration"]); v = next((s for s in j["streams"] if s["codec_type"] == "video"), {})
    n = k.split("/")[1]; n = {"brother": "sn-brother", "belt": "belt", "brine": "brine"}.get(k.split("/")[0], n); n = n if n in page else re.sub(r"-\d+$", "", n)
    t = v.get("tags", {}).get("DURATION"); vd = sum(float(x) * y for x, y in zip(t.split(":"), (3600, 60, 1))) if t else float(v.get("duration", d))
    print(k, f"{d:.3f}/{vd:.3f}", hms(d), hms(round(d)), v.get("avg_frame_rate"), page.get(n, "-"), sep="\t")
