"""words.py DIR : strings of Unreal Blueprints against shuffled letters and against strings of other formats, laid on HULL's wave. Run: PYTHON -B words.py DIR"""
import sys, itertools; from solver import *
x = np.load(sys.argv[1]+"/hull.npy"); A, B, R, P0 = .75, 12.12, 1829.72, .70; per = 3; N = int((B-A)*R)-2; z = cuts(x, [A+P0/R], R, N, per)[0]
UE = "Target object exec struct self K2Node bool ReturnValue then execute float string Default false true Vector Rotator Transform int name byte delegate class Actor Condition else WorldContextObject PlayerIndex Output_Get OutputDelegate Location Rotation Index Array Item".split()+["Return Value", "0, 0, 0", "Construction Script", "Target Array", "Input Pin", "Delta Seconds"]
OTHER = "GameObject MonoBehaviour m_Name m_Script Material Shader Texture2D Transform Renderer Mesh Camera Light Object Scene Armature Bone Curve Image Lamp World vertex normal texcoord geometry node Properties70 Objects Connections Model NodeAttribute Takes document window function prototype undefined length return typeof Element getElement kernel32.dll ntdll.dll Microsoft Windows System32 LoadLibraryA GetProcAddress .text .rdata .reloc mscorlib System String Version Culture JFIF Exif Adobe IHDR IDAT RIFF WAVEfmt".split()+["Common Files", "Program", "not found", "Error", "comment", "solid", "facet", "endloop"]
OTHER = [w for w in OTHER if w not in UE and len(w) >= 4]
def bytes_(w, le=True): L = len(w)+1; return np.r_[L, 0, 0, 0, np.frombuffer(w.encode(), "u1"), 0].astype("f4")
def place(T):
    """T: orders x bytes. Lowest misfits of each order over all places."""
    n = T.shape[1]; pos = torch.arange(3.*1, n-0., 1/per, device=dev); K = kern(pos[:, None]-torch.arange(n, device=dev, dtype=torch.float32)[None], .955, 60); m = torch.clamp(torch.tensor(T, device=dev, dtype=torch.float32)@K.T, 0, 255); W = z.unfold(0, m.shape[1], 1)[3:][::per].clamp(0, 255); W = W[:]
    return (((W**2).sum(1)[None]-2*m@W.T+(m**2).sum(1)[:, None])/m.shape[1]).clamp(min=0).sqrt()
rng = np.random.default_rng(1); places = {}
for name, S in (("UNREAL", UE), ("OTHERS", OTHER)):
    c = 0; c6 = 0
    for w in S:
        b = bytes_(w); q = b[4:-1]; U = {tuple(q)}; sh = []
        for _ in range(2000):
            t = tuple(rng.permutation(q))
            if t not in U: U.add(t); sh.append(np.r_[b[:4], t, 0])
            if len(sh) == 200: break
        if len(sh) < 5: continue
        e = place(b[None])[0]; s = place(np.array(sh)).amin(1); d = torch.sort(e)[0]; lo = s.min().item(); n = int((e < lo).sum()); ok = d[2].item() < lo; c += ok; c6 += ok and len(w) >= 6; places[w] = torch.nonzero(e < lo)[:, 0].cpu().numpy()
        print("%-7s %-20s best %5.2f %5.2f %5.2f | shuffled (%d) best %5.2f median %5.2f | places under the best shuffled: %d%s" % (name, w, d[0], d[1], d[2], len(sh), lo, s.median(), n, "  PRESENT" if ok else ""), flush=True)
    print("== %s: %d of %d present, of 6 letters and more %d" % (name, c, len(S), c6))
np.save(sys.argv[1]+"/places.npy", places, allow_pickle=True)
v = np.load(sys.argv[1]+"/hull_values.npz")["v75"]; print("Numbers before the string, mean (places): at -4 the length, at -12 the size")
for w, p in places.items():
    p = p+1
    if w in UE and len(p) >= 3 and len(w) >= 4:
        p = p[p > 40]; y = np.array([[z[(a+k)*per].item() for k in range(-20, 6)] for a in p]); m = np.median(y, 0); print("  %-14s %3d places: bytes -20 to +5 from the length: %s | length should be %d, size %d" % (w, len(p), " ".join("%.0f" % q for q in m), len(w)+1, len(w)+5))
