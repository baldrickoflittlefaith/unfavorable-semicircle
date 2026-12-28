"""python3 -I probe.py OUT.tsv LIST: one row a file by ffprobe. LIST holds paths, one a line; NAME<tab>PATH gives the name to write."""
import json, subprocess, sys
o = open(sys.argv[1], "w"); H = "file container v_codec width height fps frames v_seconds v_kbit a_codec rate channels a_seconds a_kbit bytes encoder handler created".split()
print(*H, sep="\t", file=o)
for line in open(sys.argv[2], encoding="utf-8"):
    name, _, path = line.rstrip("\n").partition("\t"); path = path or name
    r = subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", "-count_packets", "file:" + path], capture_output=True, text=True)
    try: d = json.loads(r.stdout)
    except ValueError: d = {}
    f = d.get("format", {}); v = next((s for s in d.get("streams", []) if s["codec_type"] == "video"), {}); a = next((s for s in d.get("streams", []) if s["codec_type"] == "audio"), {})
    dur = float(f.get("duration", 0) or 0)
    k = lambda s: round(int(s["bit_rate"]) / 1000) if s.get("bit_rate") else ""
    T = {x.lower(): y for x, y in f.get("tags", {}).items()}
    print(name, f.get("format_name", "?").split(",")[0], v.get("codec_name", ""), v.get("width", ""), v.get("height", ""), v.get("avg_frame_rate", ""), v.get("nb_read_packets", ""),
          v.get("duration", "") or (dur if v else ""), k(v), a.get("codec_name", ""), a.get("sample_rate", ""), a.get("channels", ""), a.get("duration", "") or (dur if a else ""), k(a), f.get("size", ""),
          T.get("encoder", ""), v.get("tags", {}).get("handler_name", "").replace("\t", " "), T.get("creation_time", ""), sep="\t", file=o, flush=True)
