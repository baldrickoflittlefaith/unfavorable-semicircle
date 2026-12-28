"""index.py : the search index of a Blueprint ("Find in Blueprints") read from public packages and from the strands of BELT and RATE. Used by the other programs here."""
import struct, pickle, re, collections, numpy as np, warnings; warnings.simplefilter("ignore")
FIELDS = "Properties Name Tooltip PinCategory SubCategory ObjectClass IsArray IsReference IsSCSComponent DefaultValue Pins Nodes Functions Macros Uber Description Components ClassName NodeGuid SchemaName Glyph GlyphColor GlyphStyleSet Comment NativeName Interfaces SubGraphs GraphDisplayName_EventGraph NoGraphTooltip UObjectDisplayNames EdGraphPin".split()
MAN = b"FindInBlueprintManager"
def entries(b):
    """list of (number, flags, kind, namespace, key, text, place) from the public bytes; stops at the first thing that is no plain entry, then goes on at the next one"""
    out = []; i = 8 if len(b) > 8 else 0
    while i < len(b) - 21:
        n, f, k = struct.unpack_from("<IIB", b, i); j = i + 9; s = []
        for _ in range(3):
            if j + 4 > len(b): s = None; break
            l = struct.unpack_from("<i", b, j)[0]; j += 4
            if not 0 <= l < 5000 or j + l > len(b) or (l and b[j + l - 1]): s = None; break
            s.append(b[j:j + max(l - 1, 0)]); j += l
        if s is None or n > 200000 or f > 64 or k not in (0, 255): i += 1; continue
        out.append((n, f, k, *s, i)); i = j
    return out
def strand(s): m = np.nanmedian(s["M"], 0); p = int(np.nanstd(m[1::2]) > np.nanstd(m[::2])); return m[p::2], s["M"][:, p::2]
def runs(o, lo=.2):
    f = np.isfinite(o); b = (np.where(f, o, 0) > lo) & f; e = np.flatnonzero(np.diff(np.r_[False, b, False].astype(int))); return [(int(a), int(z)) for a, z in zip(e[::2], e[1::2])]
