"""Two checks of nal.py.

    python3 -I check.py SCRATCHFOLDER FILE...

1. ffmpeg's own trace_headers filter must report the same unit types, the same number of each.
2. A type 14 unit, a type 12 unit and 100 stray bytes, put into a copy of the first file, must be found.
"""
import collections, mmap, os, re, struct, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # our own folder, for nal.py
import nal

scratch, files = sys.argv[1], sys.argv[2:]
for path in files:
    mine = nal.count(path, open(path, "rb").read())["nal_n"]
    p = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "trace", "-i", path, "-map", "0:v:0",
                        "-c", "copy", "-bsf:v", "trace_headers", "-f", "null", "-"], capture_output=True, text=True,
                       errors="replace")
    part = p.stderr.split("] Packet: ", 1)  # before the first packet come the headers from the box, not from samples
    theirs = collections.Counter(re.findall(r"nal_unit_type\s+[01]+ = (\d+)", part[1] if len(part) > 1 else ""))
    # ffmpeg's filter does not take apart types 14 and 20; it would name them as skipped
    skipped = len(re.findall(r"(?i)unsupported|not supported|decompos", p.stderr))
    print("same" if dict(mine) == dict(theirs) else "DIFFERENT", dict(mine), dict(theirs), "notes:", skipped,
          os.path.basename(path))

# planted units
b = bytearray(open(files[0], "rb").read())
tracks, top, _ = nal.parse_mp4(b)
video = next(t for t in tracks.values() if t["kind"] == "vide")
moov = next(x for x in top if x[0] == "moov")
mdat = next(x for x in top if x[0] == "mdat")
assert video["lenbytes"] == 4
planted = struct.pack(">I", 5) + bytes([0x0E, 1, 2, 3, 4]) + struct.pack(">I", 3) + bytes([0x0C, 0xFF, 0x80])
stray = b"\xAB" * 100
# new sample data appended as a new last box; the first sample's table entry is pointed at it
off, size = video["samples"][0]
end = off
for o, n in video["samples"]:  # the whole first chunk has to move, not only its first sample
    if o != end:
        break
    end += n
new = planted + bytes(b[off:end])
at = len(b) + 8
b += struct.pack(">I4s", 8 + len(new), b"mdat") + new
# and 100 bytes in a box of their own that no table points to
b += struct.pack(">I4s", 8 + len(stray), b"mdat") + stray
i = b.find(b"stsz", moov[1])
assert struct.unpack_from(">I", b, i + 8)[0] == 0
struct.pack_into(">I", b, i + 16, len(planted) + size)
i = b.find(b"stco", moov[1])
struct.pack_into(">I", b, i + 12, at)
r = nal.count("planted", bytes(b))
print("planted: type 14 found", r["nal_n"]["14"], "size", r["nal_bytes"]["14"], "; type 12 found", r["nal_n"]["12"],
      "; 100 stray bytes found:", [g for g in r["gaps"] if g[1] == 100])
