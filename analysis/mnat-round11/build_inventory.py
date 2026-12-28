"""python3 -B analysis/mnat-round11/build_inventory.py -> inventory.tsv, counts.txt. One row for each finding, bundled statement, connection, open question, picture, reference file, program file and instruction of mnat's repository (commit 61aed88)."""
import collections, csv, glob, json, os, re, subprocess
from resolve import H, rows, PAGES
M = H + "/../../sources/mnat-github/repo/"; J = lambda n: [json.loads(l) for l in open(M + f"findings/{n}.jsonl", encoding="utf-8")]; ST = dict(C="confirmed", R="refuted", U="used", O="already ours", P="checked in part", N="never looked at"); out = []
def add(i, kind, place, text, state, where, note=""):
    text = re.sub(r"\s+", " ", text); assert where == "-" or "NOT FOUND" not in where, (i, where); out.append([i, kind, place, text if len(text) < 420 else text[:417] + "...", state, where, note])
F = {x["id"]: x for x in J("findings")}
for i, s, w, n in rows(): x = F.pop(i); add(i, "finding", f"findings/findings.jsonl, {x['tier']}, {x['status']}", x["claim"], ST[s], w, n)
assert not F, F.keys()
for k, l in enumerate(open(H + "/parts.txt", encoding="utf-8")):
    if l[0] != "#": a, t, s, p, n = l.rstrip("\n").split("|"); assert p in PAGES, p; add(f"{a}/{k}", "statement inside a bundled finding", "findings/findings.jsonl", t, ST[s], "page " + p, n)
V = {(r[0], r[1]): r[2] for r in csv.reader(open(H + "/../mnat-round2/links/links.tsv", encoding="utf-8"), delimiter="\t")}
def link(v):
    if v.startswith(("already", "no separate")): return "already ours"
    if v.startswith("NEW and confirmed"): return "confirmed"
    if v.startswith(("contradicted", "refuted by")): return "refuted"
    return "checked in part"
def text(x): return x.get("claim") or x.get("summary") or x.get("title") or x["id"]
for x in J("connections"): v = V["link", x["id"]]; add(x["id"], "connection", "findings/connections.jsonl", text(x), link(v), "page investigation", v)
Q = [l.rstrip("\n").split("|") for l in open(H + "/questions.txt", encoding="utf-8") if l[0] != "#"]; k = 0
for x in J("series"):
    for q in x.get("open_questions", []): n, s, p, note = Q[k]; k += 1; assert int(n) == k; add(f"question-{k}", "open question", f"findings/series.jsonl, {x['id']}", q if isinstance(q, str) else json.dumps(q, ensure_ascii=False), {"A": "already ours", "S": "already ours", "P": "checked in part", "N": "never looked at"}[s], "page " + p, {"A": "answered here. ", "S": "worked on here, still open. "}.get(s, "") + note)
assert k == len(Q)
for p in sorted(os.listdir(M + "findings/gallery")):
    b = os.path.splitext(p)[0]; v = V.get(("picture", b), ""); add(b, "picture", "findings/gallery/" + p, "Picture " + b, "checked in part" if "lacks" in v or not v else "already ours", "page composite-gallery", v)
REF = dict(qt5webkit=("already ours", "brine", ""), cef_2272_x64=("already ours", "brine", ""), cef_2623_epic=("already ours", "locus", ""), cnc3_launcher=("never looked at", "locus", "the file is not held here; its three sounds and icons are read from the video in this round"), cnc3_game=("never looked at", "locus", "the file is not held here"), fairy_tail_preview=("never looked at", "loyal", "the recording is not held here"), unity_player_4_6_5=("never looked at", "lock-sound", "the file is not held here"), doom3_1_3_1=("already ours", "lock-sound", ""), agcore_5_1_20513=("already ours", "broad", ""), jfxwebkit_8u66_x64=("checked in part", "brill-49999", "the library agrees, the build not"))
for r in json.load(open(M + "manifests/references.json")): s, p, n = REF[r["id"]]; add(r["id"], "reference file", "manifests/references.json", re.sub(r"pass --ref with ", "", r["hint"]), s, "page " + p, n)
A = json.load(open(M + "manifests/archive.json")); add("archive.json", "data file", "manifests/archive.json", f"Checksums of {len(A['entries'])} files of the public collection", "already ours", "page archives", "the same collection is held here with this project's own list")
add("schema.json", "data file", "findings/schema.json", "The fields of a finding", "never looked at", "-", "no statement on the videos"); add("avatar.jpg", "picture", "assets/avatar.jpg", "Picture at the head of the README", "never looked at", "-", "no statement on the videos")
INFRA = {"cache", "error", "lib", "main", "media", "ui", "mod", "findings", "families"}
for f in subprocess.run(["git", "-C", M, "ls-files", "src"], capture_output=True, text=True).stdout.split():
    b = os.path.basename(f)[:-3]; hits = sorted({p.split("../")[-1].split("/")[0] for p in glob.glob(H + "/../mnat-*/**/*", recursive=True) if "mnat-round11/" not in p.split("../")[-1] and p.endswith((".txt", ".py", ".tsv")) and re.search(rf"\b{b}\.rs\b", open(p, encoding="utf-8", errors="replace").read())})
    src = open(M + f, encoding="utf-8").read(); doc = " ".join(l[3:].strip() for l in src.split("\n") if l.startswith("//!")) or "no description"; n = len(re.findall(r"^\s*//[/!]", src, re.M))
    if hits: s, note = "used", "named in " + ", ".join(hits)
    elif b in INFRA or f.startswith("src/cmd/") and b == "findings": s, note = "never looked at", "handles files and output; no statement on the videos"
    else: s, note = "checked in part", "its result was compared; no round names the program itself"
    add(f, "program file", f, doc, s, "-", f"{note}; {n} comment lines")
for i, t, s, n in (("README.md", "How to run the poem reader and the checks; credits", "used", "credits compared in this and earlier rounds"), ("AGENTS.md", "Rules for programs that work on the repository", "never looked at", "no statement on the videos"), (".agents/skills/ufsc-research/SKILL.md", "Method: planted cases, two models, limits stated", "used", "compared in round 9 (methods)"), (".agents/skills/clarify/SKILL.md", "Asking before large jobs", "never looked at", "no statement on the videos"), (".agents/skills/fp/SKILL.md", "Checking refusals again from the first bytes", "never looked at", "no statement on the videos"), ("commit 61aed88", "The only commit message: thanks for the goose chase :)", "used", "it dates the publication: 25 December 2026, 06:31 UTC")): add(i, "text", i, t, s, "-", n)
with open(H + "/inventory.tsv", "w", encoding="utf-8", newline="") as g: w = csv.writer(g, delimiter="\t", lineterminator="\n"); w.writerow("id kind place_in_repository text state where_here note".split()); w.writerows(out)
c = collections.Counter((r[1], r[4]) for r in out); S = list(ST.values())
with open(H + "/counts.txt", "w") as g:
    print("kind", *S, "all", sep="\t", file=g)
    for k in dict.fromkeys(r[1] for r in out): print(k, *[c[k, s] for s in S], sum(c[k, s] for s in S), sep="\t", file=g)
    print("all", *[sum(v for (a, b), v in c.items() if b == s) for s in S], len(out), sep="\t", file=g)
print(open(H + "/counts.txt").read())
