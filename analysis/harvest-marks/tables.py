"""The published code tables of checks 5 and 6, and the pair chances of English letters. Signs: 0-25 letters, 26 space, 27 anything else."""
import numpy as np, glob
AZ = "abcdefghijklmnopqrstuvwxyz"
def tab(n, d):
    t = np.full(1 << n, 27, np.int8)
    for c, v in d.items():
        for x in (v if isinstance(v, (list, tuple)) else [v]): t[x] = 26 if c == " " else AZ.index(c)
    return t
asc = {c: [ord(c), ord(c) - 32] for c in AZ} | {" ": 32}
eb = {c: [(0x81, 0x91, 0xA2)[(i >= 9) + (i >= 18)] + i - (0, 9, 18)[(i >= 9) + (i >= 18)]] for i, c in enumerate(AZ)}; eb = {c: [v[0], v[0] + 64] for c, v in eb.items()} | {" ": 0x40}
ita = dict(zip(AZ, (3, 25, 14, 9, 1, 13, 26, 20, 6, 11, 15, 18, 28, 12, 24, 22, 23, 10, 5, 16, 7, 30, 19, 29, 21, 17))) | {" ": [4, 8, 2]}
bcd = {c: (49 + i if i < 9 else 33 + i - 9 if i < 18 else 18 + i - 18) for i, c in enumerate(AZ)} | {" ": 0}
CODE = {"ASCII 7": (7, asc), "ASCII 8": (8, asc), "EBCDIC": (8, eb), "ITA2": (5, ita), "5 bits, A = 0": (5, {c: i for i, c in enumerate(AZ)} | {" ": 26}), "5 bits, A = 1": (5, {c: i + 1 for i, c in enumerate(AZ)} | {" ": [0, 27]}),
        "SIXBIT": (6, {c: 33 + i for i, c in enumerate(AZ)} | {" ": 0}), "Base64 order": (6, {c: [i + 26, i] for i, c in enumerate(AZ)}), "BCD": (6, bcd)}
TAB = {k: tab(n, d) for k, (n, d) in CODE.items()}
VARI = dict(zip(" " + AZ, "1 1011 1011111 101111 101101 11 111101 1011011 101011 1101 111101011 10111111 11011 111011 1111 111 111111 110111111 10101 10111 101 110111 1111011 1101011 11011111 1011101 111010101".split()))
MORSE = dict(zip(AZ, ".- -... -.-. -.. . ..-. --. .... .. .--- -.- .-.. -- -. --- .--. --.- .-. ... - ..- ...- .-- -..- -.-- --..".split()))
def signs(s): return np.array([AZ.find(c) if c in AZ else 26 if c.isspace() else 27 for c in s.lower()], np.int8)
def books():
    s = "".join(open(f, encoding="utf-8", errors="replace").read()[3000:-20000] for f in sorted(glob.glob("analysis/widths-and-delock/public/*[0-9].txt"))); return " ".join(s.split())
def pairs(s):
    x = signs(s).astype(int); c = np.bincount(x[:-1] * 28 + x[1:], minlength=784).reshape(28, 28) + 1.; return np.log(c / c.sum(1, keepdims=True)).astype(np.float32)
def write(s, code, order=1, gap=0, case=None):
    """the marks of a text in one code: list of 0, 1, and -1 for a mark between letters"""
    if code == "Varicode": o = "00".join(VARI.get(c, "1") for c in s.lower() if c in VARI); return np.array([int(c) for c in o])
    if code.startswith("Morse"): u = int(code[-1]); o = ("0" * 7).join(("000").join("0".join({".": "1", "-": "111"}[q] for q in MORSE[c]) for c in w if c in MORSE) for w in s.lower().split()); return np.repeat([int(c) for c in o], u)
    wide = code == "UTF-16"; n, d = (16, asc) if wide else CODE[code]; o = []
    for c in s:
        if code in ("ASCII 7", "ASCII 8", "UTF-16"): v = ord(c)
        else:
            v = d.get(c.lower())
            if v is None: continue
            if isinstance(v, (list, tuple)): v = v[1] if c.isupper() and len(v) == 2 and c != " " else v[0]
        b = [v >> i & 1 for i in range(n - 1, -1, -1)][::order]; o += b + [-1] * gap
    return np.array(o[:len(o) - gap])
