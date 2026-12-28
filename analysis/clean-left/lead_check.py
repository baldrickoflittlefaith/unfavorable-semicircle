"""Lead's check of "CLEAN's left channel lists the characters of the old MS-DOS set (code page 437), one a line, as Windows-1252". Shares no code with the other programs and uses none of their readings.
Input: CLEAN 1 (WebM), left channel, the stretches at 0:42 (781 values a second) and 11:08 (100 a second). Known from the claim: the rate and 767 values a round. Not used: where the list begins, any character, any table of Microsoft.
1. The 40 full rounds are averaged; the start inside a value and inside a line of three is the one with the highest mean peak. That gives 255 or 256 heights, one a line.
2. Prediction: Python's own codecs cp437 and cp1252. ONLY characters over 127 that exist in both sets are used (accented letters, signs); the letters and digits, which any rising ramp would fit, are left out.
3. Every place of the round is tried as the place of character 128, forwards and backwards, for code page 437 and for every other DOS or single-byte set Python has. Score: correlation of height and byte; miss: median distance in bytes after one volume and one level.
PASS, fixed before running: 437 has the best score of all sets, places and directions, over 0.99, and the runner-up at another place or set stays below 0.9. (Sets that share characters with 437 at the same numbers, such as 860, 861, 863, 865, are its variants and are listed apart.)"""
import glob, subprocess, numpy as np
f = glob.glob("archive-org/unfavorablesemicircle_201912/youtube2/*CLEAN 1-*.webm")[0]; fs = 48000
def left(a, d): return np.frombuffer(subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(a), "-t", str(d), "-i", f, "-map", "0:a:0", "-af", "pan=mono|c0=c0", "-ar", str(fs), "-f", "f32le", "-"], capture_output=True, check=True).stdout, "<f4").astype(float)
def heights(a, rate):
    """the averaged round, eight points a value, from any start"""
    n = 767; per = n * fs / rate; x = left(a, 41 * n / rate + 1); t = np.arange(0, n, 0.125); return np.mean([np.interp((k * n + t) * fs / rate, np.arange(len(x)), x) for k in range(40)], 0)
sets = ["cp437", "cp737", "cp775", "cp850", "cp852", "cp855", "cp857", "cp858", "cp860", "cp861", "cp862", "cp863", "cp864", "cp865", "cp866", "cp869", "latin_1", "iso8859_2", "iso8859_15", "cp1250", "cp1252", "mac_roman", "koi8_r"]
def table(s, to="cp1252"):
    out = {}
    for c in range(128, 256):
        try: out[c - 128] = bytes([c]).decode(s).encode(to)[0]
        except (UnicodeError, ValueError): pass
    return out
# CHANGED after the first run: that run laid lines of three round the whole loop, but 767 is not a multiple of three, so the grid slipped at the seam. It gave cp437 0.9933 at 100 a second and a wrong set, 0.968, at 781.
# Now the 128 lines are laid from every one of the 767 x 8 starts, three values apart, and nothing is assumed about the seam. Marks unchanged. Set 862 has the same signs as 437 at the numbers used and joins the variants.
VAR = {"cp437", "cp860", "cp861", "cp862", "cp863", "cp865"}
for a, rate in ((43.0, 781.0), (670.0, 100.0)):
    A = heights(a, rate); N = len(A); R = []
    for s in sets:
        T = table(s); i = np.array(list(T)); v = np.array(list(T.values()), float)
        if len(i) < 25: continue
        w = (v - v.mean()) / np.linalg.norm(v - v.mean())
        for d in (1, -1):
            G = A[(np.arange(N)[:, None] + d * 24 * i) % N]; G = G - G.mean(1, keepdims=True); r = (G @ w) / np.linalg.norm(G, axis=1); R += [(float(r[q]), s, d, q, len(i)) for q in range(N)]
    R.sort(reverse=True); b = R[0]; q0 = b[3]; T = table("cp437"); i = np.array(list(T)); v = np.array(list(T.values()), float); g = A[(q0 + b[2] * 24 * i) % N]; k = np.polyfit(g, v, 1); e = np.abs(np.polyval(k, g) - v)
    print(f"stretch at {a:.0f} s, {rate:.0f} a second: best {b[1]}, direction {b[2]}, {b[4]} characters over 127, score {b[0]:.4f}; for 437 there: median miss {np.median(e):.2f} bytes, largest {e.max():.2f} | height 1.0 = {k[0]:.1f} bytes, silence = byte {k[1]:.1f} (a plain 8-bit sound: 128 and 128)")
    best = {}; [best.setdefault(r[1], r) for r in R]; print("   best of each set:", ", ".join(f"{r[1]}{' (variant)' if r[1] in VAR else ''} {r[0]:.3f}" for r in list(best.values())[:10]))
    away = lambda r: min((r[3] - q0) % N, (q0 - r[3]) % N) > 8 or r[2] != b[2]; o = next(r for r in R if r[1] == "cp437" and away(r)); u = next(r for r in R if r[1] not in VAR); print(f"   437 more than one value away, or backwards: {o[0]:.3f}; best set that is no variant: {u[1]} {u[0]:.3f}")
    L = np.polyval(k, A[(q0 + b[2] * 24 * (np.arange(65, 127) - 128)) % N]); print("   lines 65 to 126, not used above, read as text:", "".join(chr(int(round(x))) for x in L), f"| median miss {np.median(np.abs(L - np.arange(65, 127))):.2f}")
    # ADDED after looking: where does the best set that is no variant sit, and what does it say about lines where it is not a plain ramp? And the DOS sets, which jump about as 437 does.
    print(f"   {u[1]} sits {((u[3] - q0) % N) / 24:.1f} lines after 437's place (or {((q0 - u[3]) % N) / 24:.1f} before); its bytes are the plain ramp {sum(table(u[1])[c] == c + 128 for c in table(u[1]))} of {len(table(u[1]))} times; at 437's own place it scores {max(r[0] for r in R if r[1] == u[1] and not away(r)):.3f}")
    print("   sets at 437's own place:", ", ".join(f"{s} {max(r[0] for r in R if r[1] == s and not away(r)):.2f}" for s in ("cp437", "cp850", "cp852", "cp857", "cp858", "mac_roman") if s in best), "| anywhere:", ", ".join(f"{s} {best[s][0]:.2f}" for s in ("cp850", "cp852", "cp857", "mac_roman") if s in best))
    # ADDED: the second mark was missed because a correlation ignores the scale. What volume would that rival need? A plain 8-bit sound has 128 bytes to a height of 1.
    i2 = np.array(list(table(u[1]))); g2 = A[(u[3] + u[2] * 24 * i2) % N]; print(f"   {u[1]} runs {'forwards' if u[2] > 0 else 'backwards'} there over heights that differ by only {np.ptp(g2) * 128:.1f} bytes, the floor between the characters, where its own bytes differ by 95: it would need {95 / np.ptp(g2):.0f} bytes to a height of 1. 437 needs {k[0]:.0f}")
