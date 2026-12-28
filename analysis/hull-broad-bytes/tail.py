"""tail.py DIR : public pieces of manifests at both ends of BROAD. Run: PYTHON -B tail.py DIR"""
import sys; from solver import *
x = np.load(sys.argv[1]+"/broad.npy", mmap_mode="r"); R = 4419.19; per = 3; rng = np.random.default_rng(4); S = []
S += ['<assembly xmlns="urn:schemas-microsoft-com:asm.v1" manifestVersion="1.0">\r\n  <trustInfo xmlns="urn:schemas-microsoft-com:asm.%s">\r\n    <security>\r\n      <requestedPrivileges>\r\n        <requestedExecutionLevel level="asInvoker" uiAccess="false"></requestedExecutionLevel>\r\n' % v for v in ("v2", "v3")]
S += ["<?xml version='1.0' encoding='UTF-8' standalone='yes'?>", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>', "PADDINGXXPADDINGPADDINGXXPADDINGPADDINGXX", "</assembly>PA", "  <dependency>\r\n    <dependentAssembly>\r\n      <assemblyIdentity type=", "urn:schemas-microsoft-com:compatibility.v1", "</dependentAssembly>\r\n  </dependency>\r\n</assembly>", "publicKeyToken=\"1fc8b3b9a1e18e3b\"", "publicKeyToken=\"6595b64144ccf1df\"", 'processorArchitecture="x86"', 'processorArchitecture="amd64"', 'processorArchitecture="*"', 'name="Microsoft.Windows.Common-Controls" version="6.0.0.0"', '<asmv3:application>', '<dpiAware>true</dpiAware>', '<application>', "This program cannot be run in DOS mode.\r\r\n$"]
S += ['name="Microsoft.VC%s.%s"' % (a, b) for a in ("80", "90") for b in ("CRT", "MFC", "ATL", "OpenMP", "DebugCRT")]
S += ['version="%s"' % v for v in ("8.0.50727.762", "8.0.50727.4053", "8.0.50727.6195", "8.0.50608.0", "9.0.21022.8", "9.0.30729.1", "9.0.30729.4148", "9.0.30729.6161", "9.0.30729.4940")]
S += ["{35138b9a-5d96-4fbd-8e2d-a2440225f93a}", "{4a2f28e3-53b9-4441-ba9c-d69d4a4a6e38}", "{1f676c76-80e1-4239-95bb-83d0f6d0da78}", "{8e0f7a12-bfb3-4fe8-b9a5-48fd50a15a9a}", "{e2011457-1546-43c5-a5fe-008deee3d3f0}"]
def model(s): T = torch.tensor(np.frombuffer(s.encode(), "u1").astype("f4"), device=dev); pos = torch.arange(1.5, len(s)-1.5, 1/per, device=dev); return torch.clamp(kern(pos[:, None]-torch.arange(len(s), device=dev, dtype=torch.float32)[None], .955, 60)@T, 0, 255)
for a, b in ((0, 1), (3197.3, 3198.6)):
    Z = [cuts(x, [max(a, .001)+q/8/R], R, int((b-a)*R), per)[0].clamp(0, 255) for q in range(8)]
    def lay(s): m = model(s); return min((((z.unfold(0, len(m), 1)-m)**2).mean(1).sqrt().min().item(), ((z.unfold(0, len(m), 1)-m)**2).mean(1).argmin().item()) for z in Z)
    print("%.1f to %.1f s" % (a, b))
    for s in S:
        e, i = lay(s); 
        if e < 9: c = min(lay("".join(rng.permutation(list(s))))[0] for _ in range(60)); print("  %5.1f (60 orders of its letters: %4.1f) at %.4f s %s %s" % (e, c, max(a, .001)+i/per/R, "PRESENT" if e < 6 and e < c/3 else "       ", repr(s[:110])))
