"""strings.py BROAD.npy : standard texts of compilers and libraries on every place of BROAD; misfit in bytes, against 20 orders of the same letters."""
import sys, numpy as np, torch, torch.nn.functional as F
sys.path.insert(0, __file__.rsplit("/", 2)[0]+"/hull-broad-bytes"); from solver import kern, cuts, dev
x = np.load(sys.argv[1], mmap_mode="r"); R = 4419.19; per = 2; rng = np.random.default_rng(1)
S = ["This program cannot be run in DOS mode.\r\r\n$", "Microsoft Visual C++ Runtime Library", "Runtime Error!\n\nProgram: ", "bad allocation\0", "Unknown exception\0", "abcdefghijklmnopqrstuvwxyz", "ABCDEFGHIJKLMNOPQRSTUVWXYZ", "0123456789abcdef0123456789ABCDEF"[:22], "SunMonTueWedThuFriSat", "JanFebMarAprMayJunJulAugSepOctNovDec", "CorExitProcess\0", "GetProcAddress\0", "KERNEL32.dll\0", "mscoree.dll\0", ".?AVexception@@\0", ".?AVbad_alloc@std@@\0", "`vector deleting destructor'", "`local vftable constructor closure'", "vector<T> too long\0", "invalid string position\0", "string too long\0", "v4.0.30319\0", "v2.0.50727\0", "WrapNonExceptionThrows", "System.Runtime.CompilerServices", "System.Collections.Generic", "CompilerGeneratedAttribute\0", "Microsoft Corporation", "Copyright (c) Microsoft", " inflate 1.2.3 Copyright 1995-2005 Mark Adler ", " deflate 1.2.3 Copyright 1995-2005 Jean-loup Gailly ", "<assembly xmlns=\"urn:schemas-microsoft-com:asm.v1\" manifestVersion=\"1.0\">", "D3DCOMPILER_47.dll", "Microsoft (R) HLSL Shader Compiler ", "Unreal Engine", "SetUnhandledExceptionFilter", "IsProcessorFeaturePresent", "QueryPerformanceCounter\0"]
def model(s): T = torch.tensor(np.frombuffer(s.encode("latin1"), "u1").astype("f4"), device=dev); p = torch.arange(1.5, len(s)-1.5, 1/per, device=dev); return torch.clamp(kern(p[:, None]-torch.arange(len(s), device=dev, dtype=torch.float32)[None], .955, 60)@T, 0, 255)
B = []; W = []
for s in S: W += [s]+["".join(s[i] for i in rng.permutation(len(s))) for _ in range(20)]
M = [model(s) for s in W]; best = np.full(len(W), 9e9); at = np.zeros(len(W)); L = 200000
for q in range(4):
    for a in range(10, int(len(x)/44100*R)-200, L):
        n = min(L+200, int(len(x)/44100*R)-60-a); y = cuts(x, [(a+q/4/per)/R], R, n, per)[0].clamp(0, 255); y2 = torch.cat([y.new_zeros(1).double(), (y.double()**2).cumsum(0)])
        for j in range(0, len(W), 21):
            K = torch.stack(M[j:j+21])[:, None]; m = K.shape[2]; c = F.conv1d(y[None, None], K)[0].double(); e = (y2[m:]-y2[:-m])[None]-2*c+(K[:, 0].double()**2).sum(1)[:, None]; v, i = e.min(1); v = (v.clamp(min=0)/m).sqrt().cpu().numpy(); i = i.cpu().numpy()
            for k in range(len(v)):
                if v[k] < best[j+k]: best[j+k] = v[k]; at[j+k] = (a+q/4/per+i[k]/per)/R
for j, s in enumerate(S): b = best[21*j]; o = best[21*j+1:21*j+21].min(); print("%5.1f | orders %5.1f | %8.2f s %-6s %r" % (b, o, at[21*j], "FOUND" if b < 6 and b < o/2 else "", s[:60]))
