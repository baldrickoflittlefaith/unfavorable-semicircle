#!/usr/bin/env python3
"""Downloads the videos that this project works with, and puts each file where the programs expect it.

    python3 tools/get_videos.py                       shows what there is, the sizes and the free space. Downloads nothing
    python3 tools/get_videos.py --all                 everything: about 12.4 GB to download, 21 GB on the disk
    python3 tools/get_videos.py --channel twitter     one group: first, second, stabilitory-newing, ot, twitter, third,
                                                      community-wiki, tomasf or documents
    python3 tools/get_videos.py --series locus        one series, or a video on its own
    python3 tools/get_videos.py --name "LOCUS 1*"     the files whose title fits. * stands for any letters
    python3 tools/get_videos.py --collection 2019     what comes from one place: 2019, 2023 (the two archives) or web
        ... --list                                    only names the chosen files and the size of the download
    python3 tools/get_videos.py --derive              makes the data that the website needs from the downloaded videos,
                                                      or from a part of them: the rest is then left out
    python3 tools/get_videos.py --derive --list       names these steps, their times, and which are done

Several choices narrow each other. Files that are there are checked and left alone; a wrong file is replaced. After a break,
the same command goes on where it stopped. The size and checksum of every file are compared with the lists in
tools/get_videos_lists and analysis/repeat, and the files that are missing at the end are listed with the reason.

Needs Python 3.9 or later and nothing else. The packed archive of 2023 is not downloaded whole: only the parts wanted are
fetched. To unpack them, 7-Zip (7z) or bsdtar is needed, which macOS and Windows have as "tar". Without either, the Internet
Archive unpacks each file itself, at about four seconds a file: 25 hours for the Twitter clips, a few minutes for the rest."""
import argparse
import csv
import fnmatch
import json
import lzma
import os
import re
import shutil
import struct
import subprocess
import sys
import time
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "analysis/repeat-page"))
sys.dont_write_bytecode = True
import get_files                                           # the download itself, and the check of a file

get_files.PROGRAM = "get_videos.py (Python)"               # what the servers are told

LISTS = ROOT / "tools/get_videos_lists"
FLAT = "unfavorable semicircle/"                           # the first channel, all in one folder, as in youtube1.7z
FLAT_FILES, FLAT_BYTES = 77442, 7493749437
SEVEN_ZIP_BYTES = 297615773                                # the size of youtube1.7z
PACKED_2019 = "archive-org/unfavorablesemicircle_201912/youtube1.7z"
PACKED_2023 = "archive-org/unfavorable-semicircle-archive/Unfavorable Semicircle Archive.rar"
RAR_ADDRESS = get_files.ITEM_2023.rstrip("/")
RAR_BEGIN = b"Rar!\x1a\x07\x01\0" + zlib.crc32(b"\3\1\0\0").to_bytes(4, "little") + b"\3\1\0\0"
RAR_END = bytes.fromhex("1d77565103050400")
WORK = ROOT / "archive-org/.unfinished"
FEW = 40                                                   # up to this many clips are fetched one by one
GROUPS = {"first": "First channel", "second": "Second channel", "stabilitory-newing": "Stabilitory Newing",
          "ot": "OT channel", "twitter": "Twitter", "third": "Third channel (disputed)",
          "community-wiki": "Pictures and files of the community's wiki", "tomasf": "Files of tomasf's site, from the Wayback Machine",
          "documents": "Other papers and copies"}


def table(path):
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file, delimiter="\t", quoting=csv.QUOTE_NONE))


def size_text(n):
    return f"{n / 1e9:.1f} GB" if n >= 1e9 else f"{n / 1e6:.1f} MB"


def on_disk(place):
    """The path of a file for the system. Windows needs a prefix for paths of more than 260 characters."""
    path = str(ROOT / place)
    return "\\\\?\\" + os.path.normpath(path) if os.name == "nt" else path


class File:
    """One file of the lists: group, series and name for the choice, place, size, checksum, and where it comes from.
    single: for the first channel, the path in the archive of 2023, which gives out each file alone; empty if it does not have this one."""
    __slots__ = ("group", "series", "name", "place", "size", "check", "source", "path", "first", "length", "single", "why")

    def __init__(self, *values):
        for key, value in zip(self.__slots__, values):
            setattr(self, key, value)
        self.why = ""

    def there(self):
        try:
            return os.path.getsize(on_disk(self.place)) == self.size
        except OSError:
            return False

    def good(self):
        return self.there() and get_files.is_good(on_disk(self.place), self.size, self.check)


def load():
    """Every file that can be downloaded, except the folder FLAT, whose list is inside youtube1.7z."""
    files = []
    singles = {(r["title"], r["bytes"]): r["path"] for r in table(ROOT / "analysis/repeat/files.tsv") if r["archive"] == "2023"}
    for r in table(LISTS / "files.tsv"):
        series = re.sub(r"[ _]\d+( -.*)?$", "", r["name"]).lower()
        files.append(File(r["group"], series, r["name"], r["place"], int(r["bytes"]), "sha1:" + r["sha1"], r["source"], r["path"],
                          int(r["first"] or 0), int(r["length"] or 0), singles.get((r["name"], r["bytes"]), "")))
    series = {r["series"]: r for r in table(LISTS / "series.tsv")}
    for r in table(ROOT / "analysis/repeat/clips.tsv"):
        s = series[r["series"]]
        name = os.path.basename(r["path"])
        place = s["folder"] + (name if s["group"] == "first" else r["path"])
        source = "2019-packed" if s["group"] == "first" else r["archive"]
        files.append(File(s["group"], r["series"], os.path.splitext(name)[0].lstrip("♐ "), place, int(r["bytes"]), r["checksum"],
                          source, r["path"], 0, 0, r["path"]))
    return files, series


# ---- Reading youtube1.7z. Python can undo its compression; what follows reads the list of files at its end.

def seven_zip_list(path):
    """[(first byte in the archive, packed size, settings, [(name, size, checksum, time)])] for each packed block."""
    def number():
        nonlocal at
        lead = data[at]
        at += 1
        value, mask = 0, 128
        for i in range(8):
            if not lead & mask:
                return value | (lead & mask - 1) << 8 * i
            value |= data[at] << 8 * i
            at, mask = at + 1, mask >> 1
        return value

    def expect(kind):
        nonlocal at
        if data[at] != kind:
            raise ValueError(f"{path} is not packed in the way this program knows")
        at += 1

    def flags(count):
        """A list of yes and no, or one byte for "all"."""
        nonlocal at
        at += 1
        if data[at - 1]:
            return [True] * count
        bits = [data[at + i // 8] >> 7 - i % 8 & 1 for i in range(count)]
        at += (count + 7) // 8
        return bits

    def streams():
        """The packed blocks: their places, sizes and settings, and the number, sizes and checksums of the files in each."""
        nonlocal at
        expect(6)
        begin = 32 + number()
        blocks = [{} for _ in range(number())]
        expect(9)
        for block in blocks:
            block["at"], block["packed"] = begin, number()
            begin += block["packed"]
        expect(0)
        expect(7)
        expect(11)
        if number() != len(blocks):
            raise ValueError("unknown kind of 7z file")
        expect(0)
        for block in blocks:
            if data[at:at + 5] != b"\1\x23\3\1\1":         # one step of unpacking, LZMA, with settings
                raise ValueError("unknown compression")
            block["settings"] = data[at + 6:at + 11]
            at += 11
        expect(12)
        for block in blocks:
            block["size"] = number()
        if data[at] == 10:
            at += 1
            given = sum(flags(len(blocks)))
            at += 4 * given
        expect(0)
        counts = [1] * len(blocks)
        if data[at] == 8:
            at += 1
            if data[at] == 13:
                at += 1
                counts = [number() for _ in blocks]
            sizes = []
            has_sizes = data[at] == 9
            at += has_sizes
            for block, count in zip(blocks, counts):
                block["sizes"] = [number() for _ in range(count - 1)] if has_sizes else []
                block["sizes"].append(block["size"] - sum(block["sizes"]))
                sizes += block["sizes"]
            expect(10)
            if not all(flags(len(sizes))):
                raise ValueError("a file without a checksum")
            sums = struct.unpack_from(f"<{len(sizes)}I", data, at)
            at += 4 * len(sizes)
            expect(0)
            for block in blocks:
                block["sums"], sums = sums[:len(block["sizes"])], sums[len(block["sizes"]):]
        expect(0)
        return blocks

    with open(path, "rb") as file:
        head = file.read(32)
        if head[:6] != b"7z\xbc\xaf\x27\x1c":
            raise ValueError(f"{path} is not a 7z file")
        start, length = struct.unpack_from("<QQ", head, 12)
        file.seek(32 + start)
        data, at = file.read(length), 0
        if data[0] == 23:                                  # the list is packed too
            at = 1
            block, = streams()
            file.seek(block["at"])
            data, at = unpacker(block["settings"]).decompress(file.read(block["packed"]), block["size"]), 0
    expect(1)
    expect(4)
    blocks = streams()
    expect(5)
    count = number()
    names, times, empty = [], [None] * count, [False] * count
    while (kind := number()) != 0:
        end = number() + at
        if kind == 14:                                     # entries without contents, such as folders
            empty = [data[at + i // 8] >> 7 - i % 8 & 1 for i in range(count)]
        elif kind == 17:                                   # names, in UTF-16, each ended by a zero
            names = data[at + 1:end].decode("utf-16-le").split("\0")[:-1]
        elif kind == 20:                                   # times of the files, in tenths of microseconds from 1601 on
            if all(flags(count)):
                times = [t / 1e7 - 11644473600 for t in struct.unpack_from(f"<{count}Q", data, at + 1)]
        at = end
    names, times = ([x for x, e in zip(xs, empty) if not e] for xs in (names, times))
    if len(names) != sum(len(b["sizes"]) for b in blocks):
        raise ValueError("the list of names does not fit the files")
    out, i = [], 0
    for block in blocks:
        n = len(block["sizes"])
        out.append((block["at"], block["packed"], block["settings"],
                    list(zip(names[i:i + n], block["sizes"], (f"{s:08x}" for s in block["sums"]), times[i:i + n]))))
        i += n
    return out


def unpacker(settings):
    code, dictionary = settings[0], int.from_bytes(settings[1:5], "little")
    return lzma.LZMADecompressor(lzma.FORMAT_RAW, filters=[dict(id=lzma.FILTER_LZMA1, dict_size=dictionary, lc=code % 9,
                                                                 lp=code // 9 % 5, pb=code // 45)])


def unpack_seven_zip(path, wanted):
    """wanted: {name in the archive: [places]}. Writes each file at the first of its places, and links the others to it."""
    done = 0
    for begin, packed, settings, files in seven_zip_list(path):
        last = max((i for i, f in enumerate(files) if f[0] in wanted), default=-1)
        machine, held = unpacker(settings), bytearray()
        with open(path, "rb") as file:
            file.seek(begin)
            left = packed
            for name, size, checksum, when in files[:last + 1]:
                places = wanted.get(name)
                out, crc, missing = None, 0, size
                if places:
                    part = on_disk(places[0]) + ".part"
                    os.makedirs(os.path.dirname(part), exist_ok=True)
                    out = open(part, "wb")
                while missing:
                    if not held:
                        block = b""
                        if machine.needs_input:
                            block = file.read(min(left, 1 << 20))
                            left -= len(block)
                        held += machine.decompress(block, 1 << 24)
                        continue
                    piece = bytes(held[:missing]) if len(held) > missing else bytes(held)
                    del held[:len(piece)]
                    missing -= len(piece)
                    if out:
                        out.write(piece)
                        crc = zlib.crc32(piece, crc)
                if out:
                    out.close()
                    if f"{crc:08x}" != checksum:
                        raise ValueError(f"{name} was not unpacked correctly")
                    if when:
                        os.utime(part, (when, when))
                    os.replace(part, on_disk(places[0]))
                    for other in places[1:]:
                        same_file(places[0], other)
                    done += 1
                    if done % 10000 == 0:
                        say(f"    {done:,} files unpacked")
    return done


def same_file(old, new):
    """Puts the file at a second place. Where the disk allows it, both names share the same bytes and no space is used."""
    old, new = on_disk(old), on_disk(new)
    os.makedirs(os.path.dirname(new), exist_ok=True)
    if os.path.exists(new):
        os.remove(new)
    try:
        os.link(old, new)
    except OSError:
        shutil.copy2(old, new + ".part")
        os.replace(new + ".part", new)


# ---- Downloading

def say(*words):
    print(*words, flush=True)


class Progress:
    """The share received, on one line of a terminal."""

    def __init__(self, total):
        self.total, self.got, self.begin, self.shown = total, 0, time.time(), 0

    def __call__(self, n):
        self.got += n
        if sys.stdout.isatty() and time.time() - self.shown > 1:
            self.shown = time.time()
            speed = self.got / max(self.shown - self.begin, 1)
            left = max(self.total - self.got, 0) / speed / 60 if speed else 0
            print(f"\r    {size_text(self.got)} received, {size_text(speed)} a second, about {left:.0f} minutes left   ", end="", flush=True)

    def end(self):
        if self.shown:
            print("\r" + " " * 78 + "\r", end="")


class Fetcher:
    def __init__(self, options, total):
        self.server, self.other, self.progress = options.server, options.copy, Progress(total)
        self.tool = unpacking_program()
        self.stopped = ""                                  # set if a server asks for a long pause: then nothing more is asked

    def address(self, url):
        return f"{self.server.rstrip('/')}/{url.split('://', 1)[1]}" if self.server else url

    def from_copy(self, file):
        """Takes the file from another complete copy of the project, if one was named."""
        if not self.other:
            return False
        source = Path(self.other) / file.place
        if not source.is_file() or not get_files.is_good(source, file.size, file.check):
            return False
        target = on_disk(file.place)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        copy_file(source, target + ".part")
        os.replace(target + ".part", target)
        return True

    def one(self, file, url, first=0, size=None):
        """Downloads one file and checks it. A file that arrives damaged is fetched once more."""
        if self.stopped:
            file.why = self.stopped
            return False
        target = on_disk(file.place)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        for _ in range(2):
            file.why = get_files.download(self.address(url), target + ".new", file.size, progress=self.progress)
            if file.why:
                self.stopped = file.why if file.why.startswith(get_files.PAUSE) else ""
                break
            if get_files.is_good(target + ".new", file.size, file.check):
                os.replace(target + ".new", target)
                break
            os.remove(target + ".new")
            file.why = "it arrived damaged twice: the checksum is wrong"
        time.sleep(.5)                                     # one at a time, and not in a hurry
        return not file.why

    def span(self, first, length, files):
        """A part of the packed archive of 2023, unpacked on this computer. Returns the files it did not give."""
        WORK.mkdir(parents=True, exist_ok=True)
        raw, rar, out = WORK / f"{first}-{length}.bytes", WORK / f"{first}-{length}.rar", WORK / f"{first}-{length}"
        try:
            whole = ROOT / PACKED_2023
            if whole.is_file():
                with open(whole, "rb") as source, open(raw, "wb") as target:
                    source.seek(first)
                    copy_bytes(source, target, length)
            else:
                why = self.stopped or get_files.download(self.address(RAR_ADDRESS), str(raw), length, first, self.progress)
                if why:
                    self.stopped = why if why.startswith(get_files.PAUSE) else ""
                    for file in files:
                        file.why = why
                    return files
            with open(rar, "wb") as target, open(raw, "rb") as source:     # a small archive of its own, around these bytes
                target.write(RAR_BEGIN)
                copy_bytes(source, target, length)
                target.write(RAR_END)
            os.remove(raw)
            out.mkdir(exist_ok=True)
            self.unpack(rar, out)
            left = []
            for file in files:
                source = out / "Unfavorable Semicircle Archive" / file.path
                if source.is_file() and get_files.is_good(source, file.size, file.check):
                    target = on_disk(file.place)
                    os.makedirs(os.path.dirname(target), exist_ok=True)
                    os.replace(source, target)
                    file.why = ""
                else:
                    file.why = "it could not be unpacked"
                    left.append(file)
            return left
        finally:
            if rar.exists():
                rar.unlink()
            shutil.rmtree(out, ignore_errors=True)

    def unpack(self, rar, out):
        kind, program = self.tool
        if kind == "7z":                                   # the archive also holds thousands of empty files named .mega
            command = [program, "x", "-y", "-bso0", "-bsp0", "-xr!*.mega", f"-o{out}", str(rar)]
        else:
            command = [program, "-x", "--exclude", "*.mega", "-f", str(rar), "-C", str(out)]
        done = subprocess.run(command, stdin=subprocess.DEVNULL, capture_output=True, env=unpack_settings())
        if done.returncode:
            say("   ", os.path.basename(program), "reports:", done.stderr.decode(errors="replace").strip()[-300:])


def unpack_settings():
    """bsdtar needs a language setting that knows the sign of the archer."""
    settings = dict(os.environ)
    if os.name != "nt" and "UTF" not in (settings.get("LC_ALL") or settings.get("LC_CTYPE") or settings.get("LANG") or "").upper():
        settings["LC_ALL"] = "en_US.UTF-8" if sys.platform == "darwin" else "C.UTF-8"
    return settings


def copy_bytes(source, target, length):
    while length:
        block = source.read(min(length, 1 << 22))
        if not block:
            raise ValueError("the packed archive is shorter than it should be")
        target.write(block)
        length -= len(block)


def copy_file(source, target):
    """Copies a file; on some Linux disks as a clone, which takes no space."""
    try:
        import fcntl
        with open(source, "rb") as a, open(target, "wb") as b:
            fcntl.ioctl(b, 0x40049409, a.fileno())         # FICLONE
        shutil.copystat(source, target)
    except (ImportError, OSError):
        shutil.copy2(source, target)


def unpacking_program():
    """("7z" or "tar", its path), or None. Debian, Ubuntu and Fedora leave the part for RAR out of 7-Zip."""
    for name in ("7z", "7zz", "7za"):
        if (path := shutil.which(name)) and re.search(r"\b40305\s+Rar5\b", subprocess.run([path, "i"], capture_output=True, text=True, errors="replace").stdout):
            return "7z", path
    usual = Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "7-Zip/7z.exe"
    if os.name == "nt" and usual.is_file():
        return "7z", str(usual)
    for name in ("bsdtar", "tar"):
        if path := shutil.which(name):
            told = subprocess.run([path, "--version"], capture_output=True, text=True, errors="replace").stdout
            if "bsdtar" in told:
                return "tar", path
    return None


def alone(file):
    """The address at which the Internet Archive gives out one file of the packed archive of 2023, unpacked."""
    return get_files.address("2023", file.single or file.path)


def singly(files, flat):
    """Whether these files of the first channel are fetched one by one from the archive of 2023: if they are few, and smaller than youtube1.7z."""
    return not flat and len(files) <= FEW and all(f.single for f in files) and sum(f.size for f in files) < SEVEN_ZIP_BYTES


def get(files, series, options):
    """Fetches the files that are missing or damaged."""
    say(f"Checking {len(files):,} files ...")
    missing = [f for f in files if not f.good()]
    flat = wants_flat(options)
    say(f"  {len(files) - len(missing):,} are there and good, {len(missing):,} are missing or damaged"
        + (f". The folder “{FLAT.rstrip('/')}” is checked when youtube1.7z is unpacked" if flat else ""))
    plan(missing, flat, series, options)
    if not missing and not flat:
        return []
    fetcher = Fetcher(options, download_size(missing, flat, series))
    here = {}                                              # checksum -> place, for files that are needed at two places
    for f in files:
        if f.check.startswith("sha1:") and f not in missing:
            here[f.check] = f.place

    todo = []
    for f in missing:                                      # the first channel's are unpacked, which lets them share space
        if f.source == "2019-packed" or not fetcher.from_copy(f):
            todo.append(f)
    for f in [f for f in todo if f.source in ("2019", "web")]:
        if f.check in here:
            same_file(here[f.check], f.place)
            continue
        url = f.path if f.source == "web" else get_files.address("2019", f.path)
        good = fetcher.one(f, url)
        if good:
            here[f.check] = f.place
        if f.size > 5e6 or not good and not fetcher.stopped:
            fetcher.progress.end()
            say("  ok       " if good else "  MISSING  ", size_text(f.size).rjust(9), f.name, "" if good else "- " + f.why)
    first = [f for f in todo if f.source == "2019-packed"]
    if first or flat:
        first_channel(first, flat, fetcher)
    packed = [f for f in todo if f.source == "2023"]
    if packed:
        from_2023(packed, series, fetcher)
    fetcher.progress.end()
    if WORK.is_dir() and not any(WORK.iterdir()):
        WORK.rmdir()
    return [f for f in missing if not f.good()]


def first_channel(files, flat, fetcher):
    """The first channel. All of it is in youtube1.7z, which is 20 times smaller than the files in it."""
    archive = File("first", "", "youtube1.7z", PACKED_2019, *next((f.size, f.check) for f in load()[0] if f.place == PACKED_2019),
                   "2019", "youtube1.7z", 0, 0, "")
    if not archive.good():
        if singly(files, flat):
            for f in files:
                fetcher.one(f, alone(f))
            return
        say("  youtube1.7z, the first channel,", size_text(archive.size))
        if not fetcher.from_copy(archive) and not fetcher.one(archive, get_files.address("2019", archive.path)):
            for f in files:
                f.why = "youtube1.7z did not arrive: " + archive.why
            return
        fetcher.progress.end()
    inside = {os.path.basename(name): (name, size, checksum) for block in seven_zip_list(ROOT / PACKED_2019)
              for name, size, checksum, _ in block[3]}
    wanted, apart = {}, []
    if flat:
        for name, size, checksum in inside.values():
            if not File("", "", "", name, size, "crc32:" + checksum, "", "", 0, 0, "").good():
                wanted[name] = [name]
    for f in files:
        name, size, checksum = inside.get(os.path.basename(f.path), ("", 0, ""))
        if size != f.size or f.check.startswith("crc32:") and f.check != "crc32:" + checksum:
            apart.append(f)                                # two clips differ between the two archives
        elif name not in wanted and flat:                  # the flat folder has a good copy already
            same_file(name, f.place)
        else:
            wanted.setdefault(name, []).append(f.place)
    if wanted:
        say(f"  unpacking {len(wanted):,} files of the first channel")
        unpack_seven_zip(ROOT / PACKED_2019, wanted)
    for f in apart:
        if not fetcher.from_copy(f):
            fetcher.one(f, alone(f))


def from_2023(files, series, fetcher):
    """Parts of the packed archive of 2023: whole series of clips, and long videos one by one."""
    few, spans = [], []
    clips = {}
    for f in files:
        if f.length:
            spans.append((f.first, f.length, [f], f.name))
        else:
            clips.setdefault(f.series, []).append(f)
    for name, group in clips.items():
        if len(group) <= FEW:
            few += group
        else:
            spans.append((int(series[name]["first"]), int(series[name]["length"]), group, f"{name.upper()}, {len(group):,} clips"))
    if not fetcher.tool:
        if clips:
            say("  Neither bsdtar nor a 7-Zip that can unpack RAR was found, so the files are fetched one by one. Installing bsdtar saves hours.")
        few, spans = files, []
    for first, length, group, name in sorted(spans, key=lambda s: s[0]):
        left = fetcher.span(first, length, group)
        few += left
        fetcher.progress.end()
        time.sleep(.5)
        say("  ok       " if not left else "  not yet  ", size_text(length).rjust(9), name)
    for i, f in enumerate(few, 1):
        good = fetcher.one(f, alone(f))
        if fetcher.stopped:
            for other in few[i:]:
                other.why = fetcher.stopped
            break
        if not good or f.size > 5e6 or i % 500 == 0:
            fetcher.progress.end()
            say("  ok       " if good else "  MISSING  ", size_text(f.size).rjust(9), f.name, "" if good else "- " + f.why)


# ---- What there is, and what a choice needs

def wants_flat(options):
    return options.all or options.channel == "first" and not (options.series or options.name)


def download_size(missing, flat, series):
    """The bytes that must be received for these files."""
    total = sum(f.size for f in missing if f.source in ("2019", "web")) + sum(f.length for f in missing if f.source == "2023")
    clips = {}
    for f in missing:
        if f.source == "2023" and not f.length:
            clips.setdefault(f.series, []).append(f.size)
    total += sum(sum(v) if len(v) <= FEW else int(series[k]["length"]) for k, v in clips.items())
    first = [f for f in missing if f.source == "2019-packed"]
    if (first or flat) and not (ROOT / PACKED_2019).exists() and not any(f.place == PACKED_2019 for f in missing):
        total += sum(f.size for f in first) if singly(first, flat) else SEVEN_ZIP_BYTES
    return total


def flat_missing():
    folder = ROOT / FLAT
    return 0 if folder.is_dir() and sum(1 for _ in os.scandir(folder)) >= FLAT_FILES else FLAT_BYTES


def links_work():
    """Whether two names can share one file on this disk."""
    a, b = ROOT / "tools/.link-test", ROOT / "tools/.link-test-2"
    try:
        a.write_bytes(b"")
        os.link(a, b)
        return True
    except OSError:
        return False
    finally:
        for f in (a, b):
            if f.exists():
                f.unlink()


def disk_size(missing, flat):
    """The space they take, with the largest temporary file."""
    total = sum(f.size for f in missing if f.source != "2019-packed")
    packed = [f for f in missing if f.source == "2019-packed"]
    first = sum(f.size for f in packed)
    if packed and not singly(packed, flat) and not (ROOT / PACKED_2019).exists() and not any(f.place == PACKED_2019 for f in missing):
        total += SEVEN_ZIP_BYTES
    if flat:
        total += flat_missing() + (0 if links_work() else first)
    else:
        total += first
    return total + 2 * max((f.length for f in missing), default=0) + 3 * 10 ** 8 * any(not f.length and f.source == "2023" for f in missing)


def plan(missing, flat, series, options):
    need, free = disk_size(missing, flat), shutil.disk_usage(ROOT).free
    if options.copy:
        say(f"  Taken from the copy named, where it has them. Space needed at most {size_text(need)}, free {size_text(free)}")
        return
    say(f"  To download: {size_text(download_size(missing, flat, series))}. Space needed: {size_text(need)}, with what is needed while "
        f"unpacking. Free: {size_text(free)}")
    if need + 2 * 10 ** 9 > free:
        sys.exit("There is not enough free space (2 GB are kept free). Nothing was downloaded. A part can be chosen with --channel or --series.")


def overview(files, series):
    say("What the programs of this project work with, and what is here:\n")
    say(f"{'choice':34}{'files':>8}{'here':>9}{'on disk':>11}{'download':>11}")
    groups = {}
    for f in files:
        groups.setdefault(f.group, []).append(f)
    flat_here = FLAT_FILES if not flat_missing() else 0
    here = everything = 0
    for group, title in GROUPS.items():
        fs = groups[group]
        present = [f for f in fs if f.there()]
        size = sum(f.size for f in fs)
        n, p = len(fs), len(present)
        if group == "first":
            n, p, size = n + FLAT_FILES, p + flat_here, size + (0 if links_work() else FLAT_BYTES)
        here, everything = here + p, everything + n
        say(f"{'--channel ' + group:34}{n:8,}{p:9,}{size_text(size):>11}{size_text(download_size(fs, False, series)):>11}   {title}")
    absent = [f for f in files if not f.there()]
    flat = not flat_here
    say(f"\n{here:,} of {everything:,} files are here. For the rest:")
    say(f"  to download   {size_text(download_size(absent, flat, series)) if absent or flat else 'nothing'}")
    say(f"  space needed  {size_text(disk_size(absent, flat)) if absent or flat else 'none'}")
    say(f"  space free    {size_text(shutil.disk_usage(ROOT).free)}")
    tool = unpacking_program()
    say(f"  unpacking     {'with ' + os.path.basename(tool[1]) if tool else 'neither bsdtar nor a 7-Zip that can unpack RAR was found. The Twitter clips then take about 25 hours'}")
    say("\nNothing was downloaded. --all fetches everything, -h shows the other choices.")
    elsewhere()


def elsewhere():
    rows = [r for r in table(LISTS / "elsewhere.tsv") if not (ROOT / r["place"]).exists()]
    if rows:
        say(f"\nNot obtainable with this program: {len(rows)} videos that are only on YouTube, which gives them out to its own player only.")
        say("A copy saved by other means goes to the path named. YouTube may give it in another form than the one used here.")
        for r in rows:
            say(f"  {r['address']}  {r['what']}. Used by: {r['used']}\n      {r['place']}")


# ---- The data made from the videos

def viewer(name):
    path = ROOT / "viewer" / name
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else []


def routed(start):
    return any(r["url"].startswith(start) for r in viewer("routes.json"))


def videos_have(key, share=all):
    listed = viewer("web/manifest.json")
    return bool(listed and listed["videos"]) and share(key in v for v in listed["videos"])


def lacking():
    """The files that are not here."""
    return [f for f in load()[0] if not f.there()]


def partial(missing):
    """Whether so much is missing that the website is made without it: any video, or more than a few of the other files."""
    return len(missing) > FEW or any(not f.place.startswith("sources/") for f in missing)


def videos_listed():
    """Whether the player's list has every video that is here now."""
    sys.path.insert(1, str(ROOT / "viewer"))
    import build
    listed = viewer("web/manifest.json")
    return bool(listed and listed["videos"]) and len(listed["videos"]) == len(list(build.catalog()))


def shapes_listed():
    """Whether the 3D viewer has the clouds, and every drawing in the project. BRILL needs the clips of the first channel too."""
    if (ROOT / "analysis/layout/tab.npz").exists() and not routed("/3d/clips/brill.rgb"):
        return False
    names = {f.name.removesuffix(".json") for f in (ROOT / "analysis").rglob("*.model.json")} - {"dual-parts.model"}
    return routed("/3d/dots/") and names <= {r["url"].rpartition("/")[2] for r in viewer("routes.json")}


def sounds_made():
    folder, listed = ROOT / "viewer/sounds", viewer("web/manifest.json")
    needed = {v["audio"] for v in listed["videos"] if not v["audio"].startswith("none")} if listed else set()
    return bool(needed) and needed <= set(viewer("sounds/index.json")) and all((folder / f"{h}.json").is_file() for h in needed)


def exists(*places):
    return lambda: all((ROOT / p).exists() for p in places)


def clips_for_browsers():
    """The clips in Matroska files, packed again as MP4 for browsers, picture and sound unchanged, and the later copy of BRILL 37067."""
    folder = ROOT / "archive-org/first-channel-clips"
    late = "nTceMc5r1Jw.mkv"
    if (folder / "brill").is_dir() and not (copy := folder / f"brill/♐BRILL 37067-{late}").exists():
        shutil.copy2(ROOT / "sources/web-finds/youtube-reuploads" / late, copy)
    for clip in sorted(folder.glob("*/*.mkv")):
        if not (out := clip.with_suffix(".mp4")).exists():
            part = clip.with_suffix(".part")
            subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", clip, "-map", "0:v:0", "-map", "0:a:0", "-c", "copy",
                            "-f", "mp4", part], check=True)
            part.replace(out)


def clips_done():
    folder = ROOT / "archive-org/first-channel-clips"
    names = {f.name for d in ("original", "brill") if (folder / d).is_dir() for f in os.scandir(folder / d)}
    return (any(n.startswith("♐BRILL 37067") for n in names) or bool(names) and not (folder / "brill").is_dir()) and all(n[:-4] + ".mp4" in names for n in names if n.endswith(".mkv"))


def tweets():
    shutil.copy2(ROOT / "sources/web-finds/tomasf.se/20250821112801_depth_tweets.json", ROOT / "analysis/tweets/depth.json")


CLIP_PICTURES = "wiki/_thumbs/clips.npz"
STEPS = [   # name, what it makes, minutes, measured on a busy computer with six cores, how to see that it is done, what to run
    ("clips", "the 206 clips in Matroska files, as MP4 for browsers", 1, clips_done, clips_for_browsers),
    ("tweets", "analysis/tweets/depth.json, the saved tweets of DEPTH", 0, exists("analysis/tweets/depth.json"), tweets),
    ("colours", "analysis/layout/tab.npz, color and dot of each clip of the first channel", 3, exists("analysis/layout/tab.npz"),
     ["analysis/layout/make_tab.py"]),
    ("noises", "analysis/season15/inputs/noise.pkl, the noises of season 15", 1, exists("analysis/season15/inputs/noise.pkl"),
     ["analysis/season15-page/v2/make_noise.py"]),
    ("videos", "the list of videos for the player, copies for browsers in viewer/mp4, small pictures", 80,
     videos_listed, ["viewer/build.py"]),
    ("frames", "viewer/composites, the color of every frame of every video", 120, lambda: videos_have("pixels"), ["viewer/composites.py"]),
    ("times", "when each frame is shown", 10, lambda: videos_have("rate", any), ["viewer/frames.py"]),
    ("flashes", "which videos flash, for the warning before they play", 0, lambda: videos_have("flash", any), ["viewer/flashes.py"]),
    ("3d", "the clouds of points for the 3D viewer", 0, shapes_listed, ["viewer/clouds.py"]),
    ("letters", "the spoken letters as pictures", 0, lambda: routed("/spoken/"), ["viewer/spoken.py"]),
    ("sounds", "viewer/sounds, the pictures of the soundtracks. Needs scipy", 90, sounds_made, ["viewer/sounds.py"]),
    ("wiki", "the website, first time: this lists the clips that need a small picture", 8,
     lambda: (ROOT / "wiki/_thumbs/clips.list").is_file() or (ROOT / CLIP_PICTURES).is_file(), ["wiki/build.py"]),
    ("clip-pictures", CLIP_PICTURES + ", a small picture of every clip", 60, exists(CLIP_PICTURES), ["tools/clip_thumbs.py"]),
    ("timeline", "viewer/timeline, the times of all uploads. It is part of the repository", 0,
     exists("viewer/timeline/uploads.bin", "viewer/timeline/wall.rgb"), ["viewer/timeline.py"]),
    ("wall", "the wall of clips. It is part of the repository", 0, exists("viewer/timeline/wall-dots.bin"), ["viewer/wall.py"]),
    ("wiki-again", "the website with these pictures", 5, lambda: False, ["wiki/build.py"]),
    ("server", "viewer/ufsc-viewer, the web server. Needs Go", 1,
     exists("viewer/ufsc-viewer" + (".exe" if os.name == "nt" else "")), "go"),
]
NEEDED = {"numpy": "numpy", "PIL": "Pillow", "yaml": "PyYAML", "markdown": "Markdown", "pygments": "Pygments", "scipy": "scipy"}


AFTER_VIDEOS = {"frames", "times", "3d", "letters", "sounds"}    # these steps read the list that the step "videos" makes


def left_out(some):
    """The steps that cannot be done, or are not needed, with what is here: {name: reason}. some: only a part of the files is here."""
    if not some:
        return {}
    out = {"wiki": "wiki-again builds the website from a part of the videos", "clip-pictures": "it needs all clips"}
    for name, place, reason in (("clips", "archive-org/first-channel-clips", "no clip of the first channel is here"),
                                ("noises", "archive-org/first-channel-clips/original", "the clips of the original series are not here"),
                                ("tweets", "sources/web-finds/tomasf.se/20250821112801_depth_tweets.json", "--channel tomasf fetches the file it needs")):
        if not (ROOT / place).exists():
            out[name] = reason
    if flat_missing():
        out["colours"] = "it needs all clips of the first channel"
    return out


def derive(only_list, only):
    steps = [s for s in STEPS if not only or s[0] in only]
    if only and len(steps) != len(set(only)):
        sys.exit("The steps are: " + ", ".join(s[0] for s in STEPS))
    missing = lacking()
    some = partial(missing)
    without = left_out(some)
    if only_list:
        say("The steps, in order. The times are those with all videos, on a desktop computer with six cores that had other work:\n")
        for name, makes, minutes, done, _ in steps:
            state = "left out" if name in without else "done" if done() else f"{minutes} min" if minutes else "under 1 min"
            say(f"  {name:14}{state:>12}  {makes}" + (f". Left out: {without[name]}" if name in without else ""))
        return 0
    if missing and not only:
        groups = {}
        for f in missing:
            groups[f.group] = groups.get(f.group, 0) + 1
        say(f"{len(missing):,} files have not been downloaded: " + ", ".join(f"{n:,} of {GROUPS[g]}" for g, n in groups.items()) + ".")
        if some:
            say("The website is made with the videos that are here, and says on its pages where one is missing. After further downloads, "
                "the same command adds them.\n")
    early = [n for n in only if n in AFTER_VIDEOS]
    if early and "videos" not in only and not (viewer("web/manifest.json") or {"videos": []})["videos"]:
        sys.exit(f"The step {early[0]} needs the list of videos, which the step videos makes: python3 tools/get_videos.py --derive videos")
    import importlib.util
    absent = [package for module, package in NEEDED.items() if not importlib.util.find_spec(module)
              and (package != "scipy" or any(s[0] == "sounds" and not s[3]() for s in steps))]
    if absent:
        sys.exit("Some packages of Python are missing. This command installs them, in an environment made with python3 -m venv if "
                 "the system asks for one:\n\n    python3 -m pip install " + " ".join(absent))
    for program in ("ffmpeg", "ffprobe"):
        if not shutil.which(program):
            sys.exit(f"{program} is missing. It is part of ffmpeg: https://ffmpeg.org")
    for name, makes, minutes, done, run in steps:
        if name in without:
            say(f"{name}: left out, because {without[name]}")
            continue
        if run == ["wiki/build.py"] and some:
            run = ["wiki/text_only.py"]
        if done() and not only:
            say(f"{name}: there already")
            continue
        say(f"{name}: {makes}" + (f" (about {minutes} minutes{' with all videos' if some else ''})" if minutes > 1 else ""))
        begin = time.time()
        if callable(run):
            run()
            code = 0
        elif run == "go":
            if not shutil.which("go"):
                sys.exit("Go is missing, which makes the web server: https://go.dev/dl")
            target = "ufsc-viewer" + (".exe" if os.name == "nt" else "")
            code = subprocess.run(["go", "build", "-trimpath", "-ldflags=-s", "-o", target, "."], cwd=ROOT / "viewer").returncode
        else:
            code = subprocess.run([sys.executable, *run], cwd=ROOT).returncode
            if run == ["wiki/build.py"]:
                site = ROOT / "wiki/_site"                 # it also ends with 1 if a page has a small fault
                code = 0 if site.is_dir() and site.stat().st_mtime > begin else code
        if code:
            say(f"\n{name} stopped with an error, shown above. After it is put right, the same command goes on from here.")
            return 1
        say(f"    done in {(time.time() - begin) / 60:.1f} minutes")
    if only:
        return 0
    say("\nThe website is ready. This command starts it, at http://127.0.0.1:8793 :\n")
    say("    " + os.path.join("viewer", "ufsc-viewer") + " -dir viewer")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add = parser.add_argument
    add("--all", action="store_true", help="everything")
    add("--channel", choices=list(GROUPS), help="one group")
    add("--series", help="one series or video, such as locus, lee or original-series")
    add("--name", help="title of the files, with * for any letters")
    add("--collection", choices=["2019", "2023", "web"], help="where the files come from")
    add("--list", action="store_true", help="only name the files, or the steps of --derive")
    add("--derive", nargs="*", metavar="STEP", help="make the data for the website, or only the steps named")
    add("--copy", metavar="FOLDER", help="take the files from another copy of the project, where it has them")
    add("--server", metavar="ADDRESS", help="ask this server in place of the public ones, for tests")
    options = parser.parse_args()
    if sys.stdout.encoding.lower().replace("-", "") != "utf8":
        sys.stdout.reconfigure(errors="replace")           # a window that cannot show the sign of the archer
    if options.derive is not None:
        return derive(options.list, options.derive)
    files, series = load()
    if not (options.all or options.channel or options.series or options.name or options.collection):
        overview(files, series)
        return 0
    chosen = [f for f in files if (not options.channel or f.group == options.channel)
              and (not options.series or f.series == options.series.lower())
              and (not options.name or fnmatch.fnmatchcase(f.name.lower(), options.name.lower()))
              and (not options.collection or f.source.startswith(options.collection))]
    if not chosen:
        sys.exit("No file fits this choice. The names are in tools/get_videos_lists/files.tsv and series.tsv.")
    if options.list:
        for f in chosen:
            say(f"{f.size:>12}  {'here   ' if f.there() else 'missing'}  {f.place}")
        absent, flat = [f for f in chosen if not f.there()], wants_flat(options) and bool(flat_missing())
        say(f"{len(chosen):,} file{'s' * (len(chosen) > 1)}, {size_text(sum(f.size for f in chosen))}. {len(absent):,} are missing. "
            f"To download: {size_text(download_size(absent, flat, series)) if absent or flat else 'nothing'}")
        return 0
    missing = get(chosen, series, options)
    say(f"\n{len(chosen) - len(missing):,} of {len(chosen):,} files are here and good.")
    if missing:
        say(f"{len(missing):,} are missing:")
        reasons = {}
        for f in missing:
            reasons.setdefault(f.why or "it did not arrive", []).append(f.place)
        for why, places in reasons.items():
            say("\n      ".join([f"  {why}:", *places[:50]] + [f"and {len(places) - 50:,} more, which --list names"] * (len(places) > 50)))
        say("The same command tries these again.")
    if options.all:
        elsewhere()
    return bool(missing)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        os._exit(1)
    except KeyboardInterrupt:
        sys.exit("\nStopped. The same command goes on from here.")
