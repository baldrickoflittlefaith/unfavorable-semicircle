"""manifest.py DIR : the standard manifest of Microsoft's linker, whole, on the end of BROAD. Run: PYTHON -B manifest.py DIR"""
import sys; from solver import *
x = np.load(sys.argv[1]+"/broad.npy", mmap_mode="r"); R0 = 4419.19; per = 3; rng = np.random.default_rng(2); L = {}
for nl in ("\r\n", "\n", ""):
    for hd in ("", "<?xml version='1.0' encoding='UTF-8' standalone='yes'?>"+nl):
        for lv in ("asInvoker", "requireAdministrator", "highestAvailable"):
            for ui in ("false", "true"):
                for q in ("'", '"'):
                    for cl in ("/>", "></requestedExecutionLevel>", " />"):
                        for v in ("v3", "v2"):
                            L[hd+nl.join(["<assembly xmlns=Qurn:schemas-microsoft-com:asm.v1Q manifestVersion=Q1.0Q>", "  <trustInfo xmlns=Qurn:schemas-microsoft-com:asm.%sQ>" % v, "    <security>", "      <requestedPrivileges>", "        <requestedExecutionLevel level=Q%sQ uiAccess=Q%sQ%s" % (lv, ui, cl), "      </requestedPrivileges>", "    </security>", "  </trustInfo>"]).replace("Q", q)] = 1
L = list(L)
def model(s):
    T = torch.tensor(np.frombuffer(s.encode(), "u1").astype("f4"), device=dev); pos = torch.arange(1.5, len(s)-1.5, 1/per, device=dev); return torch.clamp(kern(pos[:, None]-torch.arange(len(s), device=dev, dtype=torch.float32)[None], .955, 60)@T, 0, 255)
def lay(s, f=1., P=60):
    """Misfit of the whole and of its longest piece in steps of 60 characters, best place"""
    m = model(s); b = (9e9,)
    for q in range(8): F = cuts(x, [3197.7+q/8/R0/f], R0*f, int(.9*R0), per)[0].clamp(0, 255).unfold(0, len(m), 1); e = ((F-m)**2).mean(1).sqrt(); i = e.argmin().item(); b = min(b, (e[i].item(), i, q, F[i], m))
    return b
r = sorted((lay(s)[0], s) for s in L); print("forms tried: %d; lowest misfits of the whole: %s" % (len(L), [round(a, 1) for a, _ in r[:6]])); e, s = r[0]; b = lay(s); d = (b[3]-b[4]).cpu().numpy(); n = 30*per
print("best form:", repr(s)); print("begins at %.4f s; misfit by pieces of 30 letters: %s" % (3197.7+b[1]/per/R0, " ".join("%.1f" % np.sqrt((d[i:i+n]**2).mean()) for i in range(0, len(d), n))))
w = s.split(" "); print("rates: "+"  ".join("x%.3f %.1f" % (f, lay(s, f)[0]) for f in (.98, .99, .995, 1, 1.005, 1.01, 1.02)), "| its characters in 100 other orders: lowest %.1f; its words: %.1f" % (min(lay("".join(rng.permutation(list(s))))[0] for _ in range(100)), min(lay(" ".join(rng.permutation(w)))[0] for _ in range(100))))
