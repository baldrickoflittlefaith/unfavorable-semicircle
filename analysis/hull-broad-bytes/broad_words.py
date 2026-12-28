"""broad_words.py DIR LIST [hull] : public strings of many formats, one or two bytes a letter, laid on the whole of BROAD (or HULL, 0.8 to 12.1 s) at 8 starts to a value.
A place counts if the misfit is under 14, under a third of the wave's own size there and under half of the best of 200 orders of the same letters. Run: PYTHON -B broad_words.py DIR LIST"""
import sys, re, os; from solver import *
D = sys.argv[1]; per = 3; rng = np.random.default_rng(7); V = {}
def add(src, *S):
    for s in S:
        if len(s) >= 8: V.setdefault(s, src)
for f in open(sys.argv[2]).read().split():
    b = open(f, "rb").read()
    for m in re.finditer(rb"(?=([\x09-\x29])\0\0\0([ -~]{8,40})\0)", b):
        if m.group(1)[0] == len(m.group(2))+1: add("Unreal", m.group(2).decode())
add("Windows program", "This program cannot be run in DOS mode", "KERNEL32.dll", "kernel32.dll", "ADVAPI32.dll", "USER32.dll", "GDI32.dll", "SHELL32.dll", "ole32.dll", "OLEAUT32.dll", "MSVCR100.dll", "MSVCP120.dll", "MSVCR120.dll", "msvcrt.dll", "VCRUNTIME140.dll", "WS2_32.dll", "GetProcAddress", "LoadLibraryA", "LoadLibraryW", "GetLastError", "GetModuleHandleW", "GetModuleFileNameW", "QueryPerformanceCounter", "GetCurrentProcessId", "GetCurrentThreadId", "GetSystemTimeAsFileTime", "EnterCriticalSection", "LeaveCriticalSection", "InitializeCriticalSection", "DeleteCriticalSection", "TerminateProcess", "UnhandledExceptionFilter", "IsDebuggerPresent", "MultiByteToWideChar", "WideCharToMultiByte", "VirtualAlloc", "VirtualProtect", "CloseHandle", "CreateFileW", "WriteFile", "ReadFile", "HeapAlloc", "invalid string position", "string too long", "vector<T> too long", "bad allocation", "Unknown exception", "requestedExecutionLevel", "asInvoker", "urn:schemas-microsoft-com:asm.v1", "assemblyIdentity", "processorArchitecture", "trustInfo", "requestedPrivileges")
add("Windows words", "Microsoft-Windows-", "Microsoft Corporation", "Microsoft Visual C++ Runtime Library", "FileDescription", "FileVersion", "InternalName", "LegalCopyright", "OriginalFilename", "ProductName", "ProductVersion", "CompanyName", "StringFileInfo", "VarFileInfo", "Translation", "SOFTWARE\\Microsoft\\Windows\\CurrentVersion", "System32", "Microsoft Windows", "Operating System", "All rights reserved.")
add(".NET", "mscorlib", "System.Collections.Generic", "System.Runtime.CompilerServices", "CompilerGeneratedAttribute", "RuntimeCompatibilityAttribute", "System.Reflection", "AssemblyTitleAttribute", "UnityEngine", "Assembly-CSharp", "MonoBehaviour", "GameObject")
add("web and XML", "http://www.w3.org/", "http://schemas.microsoft.com/", "http://schemas.openxmlformats.org/", "<?xml version=\"1.0\" encoding=\"UTF-8\"", "xmlns:xsi=", "<!DOCTYPE html>", "function(", "undefined", "prototype", "document.", "getElementById", "addEventListener", "Content-Type: ", "text/html", "application/javascript", "http://ns.adobe.com/xap/1.0/", "Adobe Photoshop", "xmp.did:", "xpacket begin", "stEvt:softwareAgent")
add("compilers, open source", "std::exception", "Assertion failed", "out of memory", "invalid argument", "OpenSSL", "deflate 1.2.8 Copyright", "inflate 1.2.8 Copyright", "incorrect data check", "invalid distance code", "GCC: (GNU)", "__gmon_start__", "libgcc_s_dw2-1.dll", "Mingw-w64 runtime failure:", "basic_string", "St9exception", "OpenAL Soft", "GL_ARB_", "GL_EXT_", "gl_Position", "gl_FragColor", "uniform sampler2D", "Unreal Engine", "/Script/CoreUObject", "/Script/Engine", "FriendlyName", "BoolProperty", "ByteProperty", "StructProperty", "ObjectProperty", "ArrayProperty", "NameProperty")
add("3D formats", "Kaydara FBX Binary", "VertexNormal", "PolygonVertexIndex", "LayerElementNormal", "Properties70", "NodeAttribute", "BlenderRENDER", "endfacet", "outer loop", "vertex_normals", "facet normal", "TEXCOORD", "POSITION", "NORMAL  ")
add("logs, databases", "SQLite format 3", "CREATE TABLE", "ElfChnk", "Exif  MM", "ICC_PROFILE", "sRGB IEC61966-2.1", "Copyright (c) 1998 Hewlett-Packard Company", "mntrRGB XYZ", "Photoshop 3.0", "RIFF    WAVEfmt ")
S1 = [(s, 1) for s in V]; S2 = [(s, 2) for s in V if V[s] != "Unreal"]
def enc(s, w): b = np.frombuffer(s.encode(), "u1").astype("f4"); return b if w == 1 else np.c_[b, 0*b].ravel()
def model(T): n = T.shape[1]; pos = torch.arange(1, n-1, 1/per, device=dev); K = kern(pos[:, None]-torch.arange(-12, n+12, device=dev, dtype=torch.float32)[None], .955, 60)[:, 12:-12]; return torch.clamp(torch.tensor(T, device=dev, dtype=torch.float32)@K.T, 0, 255)
G = {}
for s, w in S1+S2: G.setdefault(len(s)*w, []).append((s, w))
print("%d strings with one byte a letter, %d with two" % (len(S1), len(S2)))
M = {L: model(np.array([enc(*q) for q in v])) for L, v in G.items()}
name, R, a0, a1, step = ("hull", 1829.725, .8, 12.1, 12.) if "hull" in sys.argv else ("broad", 4419.19, 0., 3199., 40.); x = np.load(D+"/%s.npy" % name, mmap_mode="r"); H = {}; low = {}
for a in np.arange(a0, a1, step):
    N = int((min(a1, a+step)-a)*R)
    for q in range(8):
        z = cuts(x, [a+q/8/R], R, N+60, per)[0].clamp(0, 255)
        for L, v in G.items():
            m = M[L]; P = m.shape[1]
            if P > len(z): continue
            F = z.unfold(0, P, per); f2 = (F**2).sum(1); best = torch.full((len(F),), 1e9, device=dev); arg = torch.zeros(len(F), dtype=torch.long, device=dev)
            for j in range(0, len(F), 1 << 17): e = (f2[None, j:j+(1 << 17)]-2*m@F[j:j+(1 << 17)].T+(m**2).sum(1)[:, None])/P; best[j:j+(1 << 17)], arg[j:j+(1 << 17)] = e.min(0)
            c = torch.nonzero((best < 196) & (best < F.var(1)/6 if L >= 14 else (best < 100) & (best < F.var(1)/6)))[:, 0]
            for i in c.tolist()[:300]:
                s, w = v[arg[i]]; l = list(s); sh = model(np.array([enc("".join(rng.permutation(l)), w) for _ in range(200)])); t = ((sh-F[i])**2).mean(1).sqrt().min().item(); e = best[i].clamp(min=0).sqrt().item()
                if e < t/2: k = (s, w); H.setdefault(k, {}); T = round(a+(i+q/8)/R, 2); H[k][T] = min(H[k].get(T, (99, 0)), (round(e, 1), round(t, 1)))
print("FOUND, by kind:"); K = {}
for (s, w), p in H.items(): K.setdefault((V[s], w), []).append((len(p), s, min(p.values()), sorted(p)[:4]))
for k, v in K.items():
    print("%s, %d byte(s) a letter: %d strings, %d places" % (*k, len(v), sum(q[0] for q in v)))
    for n, s, b, t in sorted(v, key=lambda r: r[2])[:12]: print("     %-40s %4d places, best misfit %.1f (best of 200 orders there %.1f), at %s s" % (repr(s) if V[s] != "Unreal" or n else s, n, *b, t))
