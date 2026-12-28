"""planted.py   The same programs on the same poem with blocks that follow a known rule or carry a known text.   nice python3 -B analysis/poem-blocks/planted.py > analysis/poem-blocks/planted.txt"""
import math, random
from lib import *
import rules
from pieces import parse
g = np.random.default_rng(77); # text used in planted_text.py: "a smart reader with no context can follow every page and how we got there and what was found at the end of the long walk by the river"
def case(slot):
    """slot blocks -> the steps that would be read: one character in 105 is replaced, a space among them too, which then shows as a mark"""
    hit = g.random(len(TEXT)) < 1 / 105; idx = [i for i, c in enumerate(TEXT) if c != " " or hit[i]]
    return Case(idx, [int(sum(slot[a:b])) for a, b in zip(idx, idx[1:])])
M_ = len(TEXT) - 1; realslot = np.array(parse(real, real.b)[2])
def natural():                                                                            # blocks by the piece rule with a chance of 0.117, no message
    return pieces_by(lambda k, i: g.random() < 0.117)
def pieces_by(choose):
    s = np.ones(M_, int); i = k = 0
    while i < len(TEXT):
        if TEXT[i] == "\r": s[i] = 0; i += 2; continue
        if TEXT[i + 1:i + 2] in ("", "\r"): i += 1; continue
        r = choose(k, i); k += 1; j = i + 1
        if r:
            while j < len(TEXT) and TEXT[j] != "\r" and (j == i + 1 or TEXT[j - 1] != " "): j += 1
            s[i:j - 1] = 0
        i = j
    return s, k
print("1 RULES. share of slots that obey (the others follow the piece rule by chance) | best rule found | p against A, B | the planted rule's own line: p A, p B"); N = 300
fam = {"code number of the next letter odd = block": (lambda i: ord(TEXT[i + 1]) & 1, "e bit 0"), "number of the character mod 7 below 4 = block": (lambda i: int((i + 1) % 7 < 4), "m number"), "letter wider than 0.5 em (Sans) = block": (None, "f width of the letter, Sans"), "place in the string mod 100 below 60 = block": ("place", "l place")}
from PIL import ImageFont
wf = ImageFont.truetype(rules.F + "Sans-Regular.ttf", 1000)
for nm, (fn, key) in fam.items():
    for share in (1, .5, .3, .15):
        s = natural()[0]; ob = g.random(M_) < share
        if fn == "place":
            p = 233
            for i in range(M_):
                if ob[i]: s[i] = int((p + 1) % 100 < 60)
                p += 1 + 235 * s[i]
        else:
            f = fn or (lambda i: int(TEXT[i + 1] not in "\r\n" and wf.getlength(TEXT[i + 1]) > 500))
            for i in range(M_):
                if ob[i]: s[i] = f(i)
        cs = case(s); out = rules.run(cs, N, quiet=True); own = [o for o in out if o[0].startswith(key)][0]; top = min(out, key=lambda o: (max(o[4], o[7]), -float(str(o[1]).split()[0]))); print("  %s | %.0f%% | %s: %s of %d | %.4f, %.4f | %s: %.4f, %.4f" % (nm, 100 * share, top[0], top[1], len(cs.b), top[4], top[7], own[1], own[4], own[7]), flush=True)
print("\n2 THE PIECE RULE ITSELF: 20 poems made by it with a chance of 0.117; steps against it after the damage:", [int(parse(c, c.b)[0]) for c in (case(natural()[0]) for _ in range(20))])
