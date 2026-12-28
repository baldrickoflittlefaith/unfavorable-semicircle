#!/usr/bin/env python3
"""Downloads the 20 font files with which small texts in the videos were compared, and puts them into analysis/ramps/data/fonts.

    python3 tools/get_fonts.py                fetches the fonts that are missing, 20 MB to download
    python3 tools/get_fonts.py --list         shows the fonts with version, license and address. Fetches nothing
    python3 tools/get_fonts.py --to FOLDER    writes them into another folder

The fonts are free, but they are other people's work, so the repository does not hold them. Each comes from the project that
makes it, or from the package archive of Arch Linux, in a fixed version. All 20 are exactly the files used in the tests: the
SHA-256 of every archive and of every font is compared with the table below. A font that is there and right is not fetched
again. Only the fonts named are taken out of an archive, and nothing else of it is written to the disk.

They are read by analysis/ramps/golden_text.py, golden_words.py and golden_drawn.py there, by analysis/bar-digits/draw.py, and
by checks/harvest/art_line.py (DejaVuSans.ttf).

Other programs in analysis/, most of them for drawing figures, look for fonts under /usr/share/fonts, at the places where Arch
Linux has them. They need the packages ttf-dejavu, ttf-liberation and noto-fonts; a few tests also need ttf-droid,
ttf-inconsolata, gsfonts, adobe-source-sans-fonts and adwaita-fonts. Other systems have the same fonts in other folders, and
the path in the program must then be changed. Tests that take every installed font give other numbers on another computer.

Verdana belongs to Microsoft and is not fetched. The tests that use it (analysis/golden-page/v2/text.py and
analysis/verdana-search) need a copy of your own; Windows and macOS contain it.

Needs Python 3.9 or later and nothing else. Two of the archives are packed with Zstandard, which Python can undo from version
3.14. An older Python needs the program zstd, or bsdtar, for these two."""
import argparse
import hashlib
import io
import os
import shutil
import subprocess
import sys
import tarfile
import time
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDER = ROOT / "analysis/ramps/data/fonts"
AGENT = "get_fonts.py (Python)"                            # what the servers are told. No person and no address
PAUSE = 2                                                  # seconds between two requests

ARCH = "https://archive.archlinux.org/packages/"
NOTO = "https://raw.githubusercontent.com/notofonts/notofonts.github.io/noto-monthly-release-2026.12.01/fonts/NotoSans/hinted/ttf/"
OFL = "SIL Open Font License 1.1"

# Version, license, address, bytes and SHA-256 of what is downloaded, folder inside it (None: the download is the font itself),
# and the fonts with their SHA-256.
SOURCES = [
    ("DejaVu 2.37+18+g9b5d1b2f, Arch Linux package 8", "Bitstream Vera license, with changes in the public domain",
     ARCH + "t/ttf-dejavu/ttf-dejavu-2.37%2B18%2Bg9b5d1b2f-8-any.pkg.tar.zst", 2734601,
     "d46da489e776dd3d74def85d6d613509db408e9de7a7e3445c63832fd3798e65", "usr/share/fonts/TTF/", {
         "DejaVuSans-Bold.ttf": "b5d64817b6331723b5e59eaaa6db90057cbed58e9733f65687f110638192359f",
         "DejaVuSans.ttf": "6038a160b491e121c1f12c7bccb4a9c8730296e3adc1086a059404ed84b7451c",
         "DejaVuSansCondensed-Bold.ttf": "586556501565e46ad356a5efcc2f6e81375230323ad5a2a1c4cc8211a6c5ef2e",
         "DejaVuSansCondensed.ttf": "309fbf4d74e8ed6884269716677d45811dcb2d8edea13d7df31efda4807d2df5",
         "DejaVuSansMono.ttf": "b5babc084554ebdd142fe099d8b7c573ff161738bca913723d3e84f5c3df1c78",
         "DejaVuSerif-Bold.ttf": "8061b471398f4903262c0050d2c9eeb96a78bdbaee759710fe1cec9386bfbe03",
         "DejaVuSerif.ttf": "ae665174c5b7fdb9b457d112db098cbe651dff847bfcf8bcb711172856d0c6b1",
     }),
    ("Liberation 2.1.5, Arch Linux package 2", OFL,
     ARCH + "t/ttf-liberation/ttf-liberation-2.1.5-2-any.pkg.tar.zst", 1603926,
     "cf3c0ae816f6086fc29481e6d82a928d35abde22924fb8cd936f13dd9fe4bd05", "usr/share/fonts/liberation/", {
         "LiberationMono-Bold.ttf": "1d8d631105d4cb6c562a0d90f591d6393007d71350c089aec81c37dc8da293ed",
         "LiberationMono-Regular.ttf": "47ed5b5fcfe6b3c9228937b05de9c769f5fa55b777d539af0f65172f0a24c90b",
         "LiberationSans-Bold.ttf": "769673c4355020b1e28a14c366a152da410ab6b16239fe883ebc35b73624835b",
         "LiberationSans-Regular.ttf": "baccc64becc3eb7d104b7c84d99f5314a0a1f896e2b3ea6c2f22fc08d2003bee",
         "LiberationSerif-Bold.ttf": "28f2d4300ee366d1ff9ca95df967a27e77987c87857fad0d9c85034405aae39d",
         "LiberationSerif-Regular.ttf": "86b9ea1c2f41bed9d7c09ccad4abc2894b33df5de60e5bbbece5d48610911870",
     }),
    ("Droid Sans of 2012-10-17, Arch Linux package 7", "Apache License 2.0",
     ARCH + "t/ttf-droid/ttf-droid-20121017-7-any.pkg.tar.xz", 3704044,
     "12a96b41cdd12f0720ae8bd810f723f4605153c0ae96b609350827a3ab25559f", "usr/share/fonts/droid/", {
         "DroidSans-Bold.ttf": "2f529a3e60c007979d95d29794c3660694217fb882429fb33919d2245fe969e9",
     }),
    ("Hack 3.003", "MIT License and Bitstream Vera license",
     "https://github.com/source-foundry/Hack/releases/download/v3.003/Hack-v3.003-ttf.tar.xz", 360136,
     "d9ed5d0a07525c7e7bd587b4364e4bc41021dd668658d09864453d9bb374a78d", "./", {
         "Hack-Bold.ttf": "5bbf531eff7f8a0c2559c9a0656718e2828a012a9b1f60b5f54006d59a4de8d4",
     }),
    ("Source Sans Pro 3.006", OFL,
     "https://github.com/adobe-fonts/source-sans/releases/download/3.006R/source-sans-pro-3.006R.zip", 9935058,
     "b22c7a4c45050ed8ae1b5293a9fd3b886d6f5150eb1e2ded429b9a11ac1602c5", "source-sans-pro-3.006R/OTF/", {
         "SourceSansPro-Black.otf": "024579a918bd01d2cef7a616d85be994f8a3fa0d51f0cd0484e3eda98a163bf7",
         "SourceSansPro-Bold.otf": "daccddbe3dd60fe10f6e8a785eda187925da6b611141024dffa43626998dfc7c",
     }),
    ("Nimbus Sans Narrow, URW base 35 fonts 20200910", "GNU Affero General Public License 3, with an exception for documents",
     "https://raw.githubusercontent.com/ArtifexSoftware/urw-base35-fonts/20200910/fonts/NimbusSansNarrow-Bold.otf", 81340,
     "6d7cec07f5a9035e208532dab35a51312aef4a7f26eb524dd614c9fcd97c3264", None, {
         "NimbusSansNarrow-Bold.otf": "6d7cec07f5a9035e208532dab35a51312aef4a7f26eb524dd614c9fcd97c3264",
     }),
    ("Noto Sans Black, Noto release 2026.12.01", OFL,
     NOTO + "NotoSans-Black.ttf", 646360,
     "5d4d9e0ded710a4603e10afebfce2c2d56fa0d216890e8915511d2a53a004c1c", None, {
         "NotoSans-Black.ttf": "5d4d9e0ded710a4603e10afebfce2c2d56fa0d216890e8915511d2a53a004c1c",
     }),
    ("Noto Sans Bold, Noto release 2026.12.01", OFL,
     NOTO + "NotoSans-Bold.ttf", 631484,
     "1df075a380fc7cb898acf64c1f7b3b4dd780de3caa860178bf929de35817a913", None, {
         "NotoSans-Bold.ttf": "1df075a380fc7cb898acf64c1f7b3b4dd780de3caa860178bf929de35817a913",
     }),
]


class Failed(Exception):
    """This source cannot be used; the reason is the text."""


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def download(address, size, check):
    try:
        with urllib.request.urlopen(urllib.request.Request(address, headers={"User-Agent": AGENT}), timeout=90) as answer:
            data = answer.read(size + 1)
    except OSError as error:
        raise Failed(f"the download failed: {error}")
    if len(data) != size or sha256(data) != check:
        raise Failed("the download is not the file that is expected")
    return data


def without_zstandard(data):
    """The .tar inside a .tar.zst, or None if neither this Python nor the program zstd can undo it."""
    try:
        from compression import zstd
        return zstd.decompress(data)
    except ImportError:
        if program := shutil.which("zstd"):
            return subprocess.run([program, "-dc"], input=data, stdout=subprocess.PIPE, check=True).stdout
        return None


def take(address, data, path):
    """The bytes of one file in an archive. Nothing is unpacked to the disk."""
    if address.endswith(".zip"):
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            return archive.read(path)
    if address.endswith(".zst"):
        tar = without_zstandard(data)
        if tar is None:
            program = shutil.which("bsdtar") or shutil.which("tar")
            out = program and subprocess.run([program, "-xOf", "-", path], input=data, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout
            if not out:
                raise Failed("unpacking needs Python 3.14 or later, or the program zstd or bsdtar")
            return out
        data = tar
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        return archive.extractfile(path).read()


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--list", action="store_true", help="show the fonts and fetch nothing")
    p.add_argument("--to", type=Path, default=FOLDER, metavar="FOLDER", help="write the fonts into this folder")
    a = p.parse_args()
    good = lambda name, check: (a.to / name).is_file() and sha256((a.to / name).read_bytes()) == check
    failed = asked = 0
    for version, terms, address, size, check, inside, fonts in SOURCES:
        missing = {n: c for n, c in fonts.items() if not good(n, c)}
        if a.list:
            print(f"{version}. License: {terms}\n  {address} ({size / 1e6:.1f} MB)")
            for n in fonts:
                print(f"    {n:30}{'missing' if n in missing else 'here'}")
            continue
        if not missing:
            print(f"{version}: here")
            continue
        if asked:
            time.sleep(PAUSE)
        asked += 1
        try:
            data = download(address, size, check)
            for n, c in missing.items():
                font = data if inside is None else take(address, data, inside + n)
                if sha256(font) != c:
                    raise Failed(f"{n} is not the file that was used")
                a.to.mkdir(parents=True, exist_ok=True)
                part = a.to / (n + ".part")
                part.write_bytes(font)
                os.replace(part, a.to / n)
            print(f"{version}: {', '.join(missing)}", flush=True)
        except (Failed, KeyError, tarfile.TarError, zipfile.BadZipFile, subprocess.CalledProcessError) as error:
            failed += len(missing)
            print(f"{version}: NOT FETCHED, {error}\n  {address}", flush=True)
    if not a.list:
        total = sum(len(s[-1]) for s in SOURCES)
        print(f"{total - failed} of {total} fonts are in {a.to}, each with the SHA-256 of the file that was used")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
