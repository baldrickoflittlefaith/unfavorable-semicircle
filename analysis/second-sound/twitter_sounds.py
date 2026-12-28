"""twitter_sounds.py FOLDER OUT.tsv : one row a clip of EL, RIA, LEE, MUL, NIL and CAB: series, file, checksum of the coded sound. FOLDER is the Twitter folder of the archive."""
import sys, pathlib, subprocess, concurrent.futures as cf
def md(f): return subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-threads", "1", "-i", str(f), "-map", "0:a:0", "-c", "copy", "-f", "md5", "-"], capture_output=True, text=True, stdin=subprocess.DEVNULL).stdout.strip()[4:]
J = [(s.name.replace(" series", ""), f) for s in sorted(pathlib.Path(sys.argv[1]).iterdir()) if s.is_dir() and s.name.split()[0] in ("EL", "RIA", "LEE", "MUL", "NIL", "CAB", "April") for f in sorted(s.rglob("*.mp4"))]
with cf.ThreadPoolExecutor(2) as p, open(sys.argv[2], "w") as o:
    for (s, f), m in zip(J, p.map(md, [f for _, f in J])): o.write("%s\t%s\t%s\n" % (s, f.name, m))
