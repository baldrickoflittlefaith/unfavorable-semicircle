"""Which version of Unreal saved the five game files? A name that no public file older than version X holds, and one that no file newer than X holds, together point to X.
The names read from each noise are in ../season15; the names and version number of 11,061 public files are in ../season15/ue4/vocab.pkl. Only names found in at least 500 public files count.
Unreal's file versions: 4.5 = 401, 4.6 = 413, 4.7 = 434, 4.8 = 451, 4.9 = 482.   Run from the project folder: nice python3 -I analysis/season-15-page/engine_version.py > analysis/season-15-page/engine_version.txt"""
import pickle, re, collections as C
T, _ = pickle.load(open("analysis/season15/ue4/vocab.pkl", "rb")); V = C.defaultdict(C.Counter)
for t in T.values():
    for n in set(t[4]): V[n][t[0]] += 1
print("public files read:", len(T))
for f, p in (("8f9439bb", "ue4"), ("d66ea459", "ue4"), ("fa8ce465", "files"), ("ff765913", "ue4"), ("d23dbbbe", "ue4"), ("0ab8597b", "ue4")):
    N = [m[2] for l in open(f"analysis/season15/{p}/names_{f}.txt") if (m := re.match(r"\s*\d+\s+(\d+) (.+?)\s+([\d.]+)$", l)) and "?" not in m[2]]
    N = [n for n in N if sum(V[n].values()) >= 500]; late = max(min(V[n]) for n in N); early = min(max(V[n]) for n in N)
    print(f, "common names read:", len(N), "\n   newest to appear, in", late, ":", [(n, sum(V[n].values())) for n in N if min(V[n]) == late], "\n   first to disappear, after", early, ":", [(n, sum(V[n].values())) for n in N if max(V[n]) == early])
