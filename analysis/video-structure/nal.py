"""List the H.264 NAL units in MP4 files and say where every byte of each file lies.

    nice python3 -I nal.py run WORKFOLDER files.jsonl    (then gzip it; WORKFOLDER holds what the header of report.py says)
    python3 -I nal.py one FILE...                        (print the counts for single files)

Reads the files only. Method and categories: PLAN.txt.
"""
import bisect, collections, glob, hashlib, json, mmap, os, re, struct, subprocess, sys, tempfile
from multiprocessing import Pool

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def boxes(b, start, end):
    """(type, start of box, start of payload, end) for each box in b[start:end]."""
    p = start
    while p + 8 <= end:
        size, kind = struct.unpack_from(">I4s", b, p)
        head = 8
        if size == 1:
            size = struct.unpack_from(">Q", b, p + 8)[0]
            head = 16
        elif size == 0:
            size = end - p
        if size < head or p + size > end or not all(32 <= c < 127 for c in kind):
            return
        yield kind.decode(), p, p + head, p + size
        p += size


def child(b, box, *path):
    for name in path:
        box = next((x for x in boxes(b, box[2], box[3]) if x[0] == name), None)
        if box is None:
            return None
    return box


def u32(b, p):
    return struct.unpack_from(">I", b, p)[0]


def table_samples(b, stbl):
    """(offset, size) of every sample listed in a sample table."""
    stsz = child(b, stbl, "stsz")
    if stsz is None:
        return []
    fixed, n = u32(b, stsz[2] + 4), u32(b, stsz[2] + 8)
    sizes = [fixed] * n if fixed else list(struct.unpack_from(">%dI" % n, b, stsz[2] + 12))
    co = child(b, stbl, "stco")
    wide = co is None
    if wide:
        co = child(b, stbl, "co64")
    stsc = child(b, stbl, "stsc")
    if not n or co is None or stsc is None:
        return []
    nc = u32(b, co[2] + 4)
    offs = struct.unpack_from(">%d%s" % (nc, "Q" if wide else "I"), b, co[2] + 8)
    runs = [struct.unpack_from(">III", b, stsc[2] + 8 + 12 * i) for i in range(u32(b, stsc[2] + 4))]
    out, s = [], 0
    for i, (first, per, _) in enumerate(runs):
        last = runs[i + 1][0] - 1 if i + 1 < len(runs) else nc
        for c in range(first - 1, last):
            p = offs[c]
            for _ in range(per):
                if s >= n:
                    return out
                out.append((p, sizes[s]))
                p += sizes[s]
                s += 1
    return out


def parse_mp4(b):
    """tracks {id: dict(kind, codec, lenbytes, samples)}, top-level boxes, end of the last box."""
    top = list(boxes(b, 0, len(b)))
    tracks, trex = {}, {}
    moov = next((x for x in top if x[0] == "moov"), None)
    for trak in (x for x in boxes(b, moov[2], moov[3]) if x[0] == "trak"):
        tkhd = child(b, trak, "tkhd")
        tid = u32(b, tkhd[2] + (20 if b[tkhd[2]] else 12))
        hdlr = child(b, trak, "mdia", "hdlr")
        kind = bytes(b[hdlr[2] + 8:hdlr[2] + 12]).decode("latin1")
        name = bytes(b[hdlr[2] + 24:hdlr[3]]).split(b"\0")[0].decode("utf-8", "replace")
        stbl = child(b, trak, "mdia", "minf", "stbl")
        stsd = child(b, stbl, "stsd")
        entry = next(boxes(b, stsd[2] + 8, stsd[3]))
        lenbytes = None
        if entry[0] in ("avc1", "avc3"):
            avcc = next((x for x in boxes(b, entry[2] + 78, entry[3]) if x[0] == "avcC"), None)
            lenbytes = (b[avcc[2] + 4] & 3) + 1
        tracks[tid] = dict(kind=kind, codec=entry[0], name=name, lenbytes=lenbytes,
                           samples=table_samples(b, stbl))
    mvex = child(b, moov, "mvex")
    if mvex:
        for x in boxes(b, mvex[2], mvex[3]):
            if x[0] == "trex":
                trex[u32(b, x[2] + 4)] = u32(b, x[2] + 16)
    for moof in (x for x in top if x[0] == "moof"):
        prev_end = moof[1]
        for traf in (x for x in boxes(b, moof[2], moof[3]) if x[0] == "traf"):
            tfhd = child(b, traf, "tfhd")
            flags, tid = u32(b, tfhd[2]) & 0xFFFFFF, u32(b, tfhd[2] + 4)
            p = tfhd[2] + 8
            base = moof[1] if (flags & 0x020000 or prev_end == moof[1]) else prev_end
            if flags & 1:
                base = struct.unpack_from(">Q", b, p)[0]
                p += 8
            p += 4 * bool(flags & 2) + 4 * bool(flags & 8)
            default = u32(b, p) if flags & 0x10 else trex.get(tid, 0)
            pos = base
            for trun in (x for x in boxes(b, traf[2], traf[3]) if x[0] == "trun"):
                f, n = u32(b, trun[2]) & 0xFFFFFF, u32(b, trun[2] + 4)
                q = trun[2] + 8
                if f & 1:
                    pos = base + struct.unpack_from(">i", b, q)[0]
                    q += 4
                q += 4 * bool(f & 4)
                for _ in range(n):
                    q += 4 * bool(f & 0x100)
                    size = default
                    if f & 0x200:
                        size = u32(b, q)
                        q += 4
                    q += 4 * bool(f & 0x400) + 4 * bool(f & 0x800)
                    tracks[tid]["samples"].append((pos, size))
                    pos += size
            prev_end = pos
    return tracks, top, (top[-1][3] if top else 0)


def sei_messages(nal):
    """(payload type, bytes) for each message in a type 6 unit."""
    r = nal[1:].replace(b"\0\0\3", b"\0\0")
    p, out = 0, []
    while p < len(r) and r[p:] != b"\x80":
        vals = []
        for _ in range(2):
            v = 0
            while p < len(r) and r[p] == 255:
                v += 255
                p += 1
            if p >= len(r):
                return out + [(-1, r)]
            v += r[p]
            p += 1
            vals.append(v)
        if p + vals[1] > len(r):
            return out + [(-1, r)]
        out.append((vals[0], r[p:p + vals[1]]))
        p += vals[1]
    return out


def readable(data):
    """Runs of 6 or more printable characters, the only text we read from a note."""
    return " | ".join(m.decode() for m in re.findall(rb"[ -~]{6,}", data))


def count(path, b):
    tracks, top, last = parse_mp4(b)
    r = dict(size=len(b), nal_n=collections.Counter(), nal_bytes=collections.Counter(), prefix=0,
             where=collections.Counter(), sei=collections.Counter(), problems=[], gaps=[],
             codecs=[t["codec"] for t in tracks.values()], handlers=sorted({t["name"] for t in tracks.values()}),
             boxes=collections.Counter(), zeros=0, careless=collections.Counter(), pict_bytes_by_type=None)
    spans = []  # (start, end, label)
    for t in tracks.values():
        label = {"vide": "video", "soun": "audio"}.get(t["kind"], "other track " + t["kind"])
        nl = t["lenbytes"]
        for off, size in t["samples"]:
            if off + size > len(b):
                r["problems"].append("sample past end of file")
                continue
            spans.append((off, off + size, label))
            if nl is None:
                continue
            p, end = off, off + size
            while p < end:
                if p + nl > end:
                    r["problems"].append("%d loose bytes at %d" % (end - p, p))
                    r["nal_bytes"]["unparsed"] += end - p
                    break
                n = int.from_bytes(b[p:p + nl], "big")
                if n == 0 or p + nl + n > end:
                    r["problems"].append("bad unit length at %d, %d bytes left in sample" % (p, end - p))
                    r["nal_bytes"]["unparsed"] += end - p
                    break
                head = b[p + nl]
                kind = head & 31
                r["prefix"] += nl
                r["nal_n"][str(kind)] += 1
                r["nal_bytes"][str(kind)] += n
                if head & 0x80:
                    r["problems"].append("forbidden bit set at %d" % (p + nl))
                k = 0
                while k < n - 1 and b[p + nl + n - 1 - k] == 0:
                    k += 1
                r["zeros"] += k
                if kind == 6:
                    for ptype, data in sei_messages(bytes(b[p + nl:p + nl + n])):
                        r["sei"][json.dumps([ptype, readable(data)])] += 1
                p += nl + n
    # where every byte lies
    spans.sort()
    for x, y in zip(spans, spans[1:]):
        if y[0] < x[1]:
            r["problems"].append("samples overlap at %d" % y[0])
            break
    for s, e, label in spans:
        r["where"][label] += e - s
    starts = [s for s, _, _ in spans]
    for kind, s, p, e in top:
        r["boxes"][kind] += e - s
        if kind != "mdat":
            r["where"]["box " + kind] += e - s
            continue
        r["where"]["mdat header"] += p - s
        at = p
        for i in range(bisect.bisect_left(starts, p), bisect.bisect_left(starts, e)):
            if spans[i][0] > at:
                r["gaps"].append((at, spans[i][0] - at))
            at = max(at, spans[i][1])
        if e > at:
            r["gaps"].append((at, e - at))
    r["where"]["unreferenced in mdat"] = sum(n for _, n in r["gaps"])
    r["where"]["after last box"] = len(b) - last
    if sum(r["where"].values()) != len(b):
        r["problems"].append("bytes do not add up: %d of %d" % (sum(r["where"].values()), len(b)))
    # careless scan: 00 00 01 followed by a header byte of type 14
    for m in re.finditer(rb"\x00\x00\x01[\x0e\x2e\x4e\x6e]", b):
        i = bisect.bisect_right(starts, m.start()) - 1
        r["careless"][spans[i][2] if i >= 0 and m.start() < spans[i][1] else "outside samples"] += 1
    r["gaps"] = r["gaps"][:20]
    r["problems"] = r["problems"][:20]
    return r


def one(job):
    group, path, tmpdir = job
    try:
        with open(path, "rb") as f:
            b = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
        md5 = hashlib.md5(b).hexdigest()
        if path.endswith(".mkv"):  # same coded pictures, copied into an MP4 in the scratch folder to be read
            fd, tmp = tempfile.mkstemp(suffix=".mp4", dir=tmpdir)
            os.close(fd)
            try:
                p = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", path, "-map", "0:v:0",
                                    "-c", "copy", "-f", "mp4", tmp], capture_output=True)
                if p.returncode:
                    return dict(group=group, path=path, md5=md5, error="ffmpeg could not copy it")
                with open(tmp, "rb") as f:
                    r = count(path, f.read())
            finally:
                os.unlink(tmp)
        else:
            r = count(path, b)
        r.update(group=group, path=path, md5=md5)
        return r
    except Exception as e:
        return dict(group=group, path=path, error=repr(e))


def jobs(work):
    """(group, path). The order decides which copy of a duplicate is kept: the earlier group wins."""
    g = lambda pattern, root=ROOT: sorted(glob.glob(os.path.join(glob.escape(root), pattern), recursive=True))
    ex = "archive-org/unfavorable-semicircle-archive/extracted/Unfavorable Semicircle Archive"
    rar = os.path.join(work, "rar-x", "Unfavorable Semicircle Archive")
    out = []
    add = lambda group, paths: out.extend((group, p) for p in paths)
    mp4_without_mkv = lambda d: [p for p in g(d + "/*.mp4") if not os.path.exists(p[:-4] + ".mkv")]
    add("1 first channel: numbered clips", mp4_without_mkv("archive-org/first-channel-clips/original"))
    add("2 first channel: BRILL clips", mp4_without_mkv("archive-org/first-channel-clips/brill"))
    add("1 first channel: numbered clips", g("unfavorable semicircle/♐[0-9]*.mp4", os.path.join(work, "yt1-x")))
    add("3 first channel: single and OR videos", g("one-offs/first-channel/*.mp4") + g(ex + "/First Youtube/**/*.mp4")
        + g("unfavorable semicircle/OR_*.mp4", os.path.join(work, "yt1-x")))
    add("4 second channel", g("Second YouTube/**/*.mp4", rar) + g("one-offs/second-channel/*.mp4")
        + g("archive-org/unfavorablesemicircle_201912/youtube2/*.mp4"))
    add("5 stabilitory newing", g("Stabilitory Newing/**/*.mp4", rar) + g("stabilitory-newing-BELT/*.mp4")
        + g("one-offs/stabilitory-newing/*.mp4"))
    add("6 third channel", g("Third YouTube/**/*.mp4", rar) + g(ex + "/Third YouTube/**/*.mp4")
        + g("sources/web-finds/third-channel-live/*.mp4"))
    add("7 other channels: CULLET, DEPTH joined", g("one-offs/ot-channel/*.mp4") + g("one-offs/twitter/**/*.mp4"))
    add("8 reuploads by other people", g("sources/web-finds/youtube-reuploads/*.mp4")
        + g("sources/web-finds/youtube-stabilitory-newing-reupload/*.mp4") + g("archive-org/youtube-VnKjjBgF3Vc/*.mp4")
        + g("sources/web-finds/tomasf.se/*.mp4") + g("viewer/review/source/*.mp4"))
    add("9 Twitter (not YouTube)", g(ex + "/Twitter/**/*.mp4"))
    add("C control: other people's videos about it (mkv)", g("sources/web-finds/youtube-feb2016-coverage/*.mkv"))
    add("M mkv downloads, project (not MP4)", g("archive-org/first-channel-clips/*/*.mkv") + g("one-offs/first-channel/*.mkv"))
    add("N mkv downloads, reuploads (not MP4)", g("sources/web-finds/youtube-reuploads/*.mkv"))
    return out


if __name__ == "__main__":
    if sys.argv[1] == "one":
        for p in sys.argv[2:]:
            print(json.dumps(one(("-", p, tempfile.gettempdir())), ensure_ascii=False))
    else:
        work, outfile = sys.argv[2], sys.argv[3]
        todo = [(g, p, work) for g, p in jobs(work)]
        print(len(todo), "files")
        with Pool(2) as pool, open(outfile, "w") as f:
            for r in pool.imap(one, todo, chunksize=20):
                p = r["path"]  # written relative, so that results name no home folder
                r["path"] = os.path.relpath(p, ROOT) if p.startswith(ROOT + os.sep) else "WORK/" + os.path.relpath(p, work)
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
