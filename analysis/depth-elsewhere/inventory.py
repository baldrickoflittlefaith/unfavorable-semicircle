"""What we hold with sound, and what analysis/depth/elsewhere.py had searched. python3 -I inventory.py > inventory.txt ; writes list.tsv (id, seconds, channels, seconds searched before, path)"""
import csv, subprocess, json, pathlib, collections
from concurrent.futures import ThreadPoolExecutor
P = pathlib.Path(__file__).resolve().parents[2]
rows = [r for r in csv.DictReader(open(P/"analysis/mp3-survey/inventory.tsv"), delimiter="\t") if not r["group"].startswith("#")]
ext = {".mp4", ".mkv", ".webm", ".m4a", ".mp3", ".wav", ".flac", ".ogg", ".opus", ".mov"}
def probe(f):
    j = json.loads(subprocess.run(["ffprobe","-v","error","-select_streams","a:0","-show_entries","stream=channels,sample_rate:format=duration","-of","json",str(f)],capture_output=True).stdout or b"{}")
    s = (j.get("streams") or [None])[0]; g = "web-finds" if "web-finds" in str(f) else "archive-org other"
    if not s: return dict(group=g, file=str(f.relative_to(P)), codec="none", audio_md5="", seconds="", channels="")
    m = subprocess.run(["ffmpeg","-nostdin","-v","error","-i",str(f),"-map","0:a:0","-c","copy","-f","md5","-"],capture_output=True,text=True).stdout.strip()[4:]
    return dict(group=g, file=str(f.relative_to(P)), codec="x", audio_md5=m, seconds=j["format"].get("duration","0"), channels=str(s["channels"]))
held = {r["file"] for r in rows}
# everything else on disk that isn't ours: archive-org files missing from the inventory (not the first-channel clips, which it takes one per fingerprint), and web finds
more = [f for d in ("archive-org", "sources", "one-offs", "brine", "stabilitory-newing-BELT", "stabilitory-newing-BROTHER", "lock-audio-composites") for f in sorted((P/d).rglob("*")) if f.suffix.lower() in ext and f.is_file()
        and "first-channel-clips" not in str(f) and str(f.relative_to(P)) not in held]
with ThreadPoolExecutor(2) as ex: rows += list(ex.map(probe, more))
md = {r["audio_md5"]: r for r in reversed(rows) if r["codec"] != "none"}
by = {r["file"]: r["audio_md5"] for r in rows if r["codec"] != "none"}
clip = {pathlib.Path(r["path"]).name: r["audio_md5"] for r in csv.DictReader(open(P/"analysis/videos.csv"))}
before = collections.defaultdict(float); lost = []
for name, cap in (("elsewhere_list.txt", 1200), ("elsewhere_list_2.txt", 300)):
    done = {l.rstrip("\n").split("\t")[-1] for l in open(P/"analysis/depth/elsewhere_whole.tsv")}
    for l in open(P/"analysis/depth"/name):
        l = l.rstrip("\n"); f = l.removesuffix(" *")
        if f not in done: continue
        m = by.get(f) or clip.get(pathlib.Path(f).name)
        if not m: lost.append(f); continue
        if m in md: before[m] = max(before[m], min(float(md[m]["seconds"] or 0), 1e9 if l.endswith(" *") else cap))
g = collections.OrderedDict()
o = open(pathlib.Path(__file__).with_name("list.tsv"), "w")
for r in rows:
    k = g.setdefault(r["group"], [0, 0, 0, 0., 0., 0]); k[0] += 1; k[1] += r["codec"] == "none"
for m, r in md.items():
    k = g[r["group"]]; s = float(r["seconds"] or 0)
    k[2] += 1; k[3] += s; k[4] += before[m]; k[5] += before[m] > 0
    if "DEPTH concat" not in r["file"]: o.write(f"{m[:8]}\t{s:.1f}\t{r['channels']}\t{before[m]:.0f}\t{r['file']}\n")
print("group | files | no sound | distinct soundtracks | hours of them | searched before | hours searched before")
for a, k in g.items(): print(f"{a} | {k[0]} | {k[1]} | {k[2]} | {k[3]/3600:.2f} | {k[5]} | {k[4]/3600:.2f}")
t = [sum(k[i] for k in g.values()) for i in range(6)]; print(f"all | {t[0]} | {t[1]} | {t[2]} | {t[3]/3600:.2f} | {t[5]} | {t[4]/3600:.2f}")
print("searched before but not matched to a row:", len(lost), lost[:3]); print("no sound:", collections.Counter(pathlib.Path(r["file"]).name if "clips" not in r["file"] else "first-channel clip" for r in rows if r["codec"] == "none").most_common(30))
