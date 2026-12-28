"""Second check, written apart from the other scripts: does BRINE 0 play Google's published licence text, as plain bytes, 5,000 a second? The text is that of the BSD licence as printed at the head of many files of WebKit and Chromium.
Score: root mean square miss in letter codes over the 1,400 letters, with one offset and a slow drift (mean of 101 letters) taken off both; the scale comes from the spread of the first half of the text and the score from the second half. Control: the text backwards, and with its lines in another order.
   python lead_check.py SOUND"""
import sys, subprocess, numpy as np
from scipy.signal import resample_poly, fftconvolve
T = """ Google Inc. All rights reserved.
 *
 * Redistribution and use in source and binary forms, with or without
 * modification, are permitted provided that the following conditions are
 * met:
 *
 *     * Redistributions of source code must retain the above copyright
 * notice, this list of conditions and the following disclaimer.
 *     * Redistributions in binary form must reproduce the above
 * copyright notice, this list of conditions and the following disclaimer
 * in the documentation and/or other materials provided with the
 * distribution.
 *     * Neither the name of Google Inc. nor the names of its
 * contributors may be used to endorse or promote products derived from
 * this software without specific prior written permission.
 *
 * THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
 * "AS IS" AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
 * LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
 * A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
 * OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
 * SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
 * LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
 * DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
 * THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
""".replace("\n", "\r\n")
a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", sys.argv[1], "-map", "0:a:0", "-ac", "2", "-ar", "40000", "-f", "f32le", "-"], capture_output=True).stdout, "<f4").reshape(-1, 2); x = (a[:, 0] - a[:, 1] * .594).astype(float)
def flat(v, w=101): return v - np.convolve(np.pad(v, w // 2, mode="edge"), np.ones(w) / w, "valid")
def look(name, b, show=False):
    h = flat(np.asarray(b, float)); n = len(h); m = n // 2; best = (9, 0, 0, 0)
    for p in range(8):
        y = flat(x[p::8]); c = fftconvolve(y, h[:m][::-1], "valid"); e = fftconvolve(y * y, np.ones(m), "valid"); r = c / np.sqrt(np.maximum(e, 1e-9) * (h[:m] @ h[:m])); r = r[:len(y) - n]; i = int(np.argmax(np.abs(r))); g = c[i] / (h[:m] @ h[:m])
        q = y[i + m:i + n] / g; k = np.corrcoef(q, h[m:])[0, 1]; best = min(best, (1 - k, i, p, float(np.sqrt(((q - h[m:]) ** 2).mean())), float(r[i])))
    print(f"{name:26s} first half finds byte {best[1]:7d} ({best[1] / 5000:.2f} s) at {abs(best[4]):.3f};  second half, not used for finding: likeness {1 - best[0]:.3f}, miss {best[3]:.1f} letter codes (spread of the text {h[m:].std():.1f})")
b = np.frombuffer(T.encode(), np.uint8); L = T.split("\r\n"); rng = np.random.default_rng(1); print(len(b), "letters"); look("licence, CR LF", b); look("licence, LF only", np.frombuffer(T.replace("\r", "").encode(), np.uint8)); look("backwards", b[::-1]); look("lines in another order", np.frombuffer("\r\n".join(L[i] for i in rng.permutation(len(L))).encode(), np.uint8))
