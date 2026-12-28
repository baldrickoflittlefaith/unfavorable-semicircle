"""probe.py: what each file says about itself -> probe.tsv. Run: nice python3 -I analysis/file-habits/probe.py"""
import csv, json, subprocess
from concurrent.futures import ThreadPoolExecutor
rows = list(csv.DictReader(open("analysis/file-habits/files.tsv"), delimiter="\t"))
def one(r):
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", r["path"]], capture_output=True, text=True).stdout or "{}")
    v = next((s for s in j.get("streams", []) if s["codec_type"] == "video"), {}); a = next((s for s in j.get("streams", []) if s["codec_type"] == "audio"), {})
    return [r["account"], r["work"], r["item"], v.get("codec_name"), v.get("width"), v.get("height"), v.get("sample_aspect_ratio"), v.get("avg_frame_rate"), v.get("r_frame_rate"), v.get("nb_frames"), v.get("duration"), v.get("color_range"), v.get("color_space"), v.get("start_time"), a.get("codec_name"), a.get("sample_rate"), a.get("channels"), a.get("duration"), a.get("start_time"), j.get("format", {}).get("duration"), r["path"]]
with ThreadPoolExecutor(3) as ex: out = list(ex.map(one, rows))
open("analysis/file-habits/probe.tsv", "w").write("account work item vcodec w h sar fps rfps nbf vdur range matrix vstart acodec arate ach adur astart dur path".replace(" ", "\t") + "\n" + "".join("\t".join("" if x is None else str(x) for x in r) + "\n" for r in out))
