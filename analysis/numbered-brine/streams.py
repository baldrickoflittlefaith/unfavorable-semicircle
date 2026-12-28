"""Are two uploads the same recording, bit for bit? Compares the encoded picture and sound inside each file, leaving out the file's own header.
Run from the project folder: python3 -I analysis/numbered-brine/streams.py"""
import glob, subprocess, os
Y = "archive-org/unfavorablesemicircle_201912/youtube2/"
pairs = [(Y + "♐BROTHER 2-hgx*", Y + "♐BROTHER 2-mRR*")] + [(Y + n + "-*", f"brine/BRINE {b}-*") for n, b in zip("260265 673624 160096 629096 544105 537539 953125 254167 347862 113450".split(), (0, 1, 2, 3, 4, 6, 7, 8, 9, 10))]
def md5(f, s):
    return subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", f"0:{s}:0", "-c", "copy", "-f", "md5", "-"], capture_output=True, text=True, check=True).stdout.strip()[4:]
for p in pairs:
    a, b = (glob.glob(x)[0] for x in p)
    x, y = open(a, "rb").read(), open(b, "rb").read()
    diff = sum(i != j for i, j in zip(x, y)) if len(x) == len(y) else "sizes differ"
    print(os.path.basename(a), "|", os.path.basename(b), "| bytes", len(x), len(y), "| differing bytes", diff, "| picture", "same" if md5(a, "v") == md5(b, "v") else "DIFFERENT", "| sound", "same" if md5(a, "a") == md5(b, "a") else "DIFFERENT")
