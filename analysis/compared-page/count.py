#!/usr/bin/env python3
"""count.py: every count on the page, from series.csv. python3 -B analysis/compared-page/count.py > analysis/compared-page/count.txt"""
import csv, collections, os
R = list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "series.csv"), encoding="utf-8")))
C = collections.Counter
A = [r for r in R if r["standing"] == "accepted"]; D = [r for r in R if r["standing"] == "disputed"]; O = [r for r in R if r["standing"] == "OT"]
S = [r for r in A if r["name"].startswith("Season")]; W = [r for r in A if r not in S]
def say(t, *x): print(f"{t}:", *x)
names = lambda rs: ", ".join(r["name"] for r in rs)
has = lambda r, k: k in r["sound"].split("; ")
say("rows", len(R), "| accepted", len(A), "of which seasons", len(S), "| OT", len(O), "| disputed", len(D)); say("rows by channel", dict(C(r["channel"] for r in R)))
print("\n1. SIZE OF THE FRAME"); 
for t, g in (("accepted without seasons", W), ("seasons", S), ("OT", O), ("disputed", D)): say(t, dict(C(r["frame_size"] for r in g)))
say("frame by size, all", dict(C((r["frame"], r["frame_size"] == "50 x 50") for r in R if r["frame_size"])))
say("not 50 x 50", names(r for r in R if r["frame_size"] not in ("", "50 x 50")))
print("\n2. WHAT A FRAME IS, AND WHETHER THE SOURCE IS KNOWN")
for k in ("one colour", "bars", "four colours", "still", "pattern", ""): g = [r for r in R if r["frame"] == k]; say(k or "(empty)", len(g), dict(C(r["source"] for r in g)), "| without seasons", dict(C(r["source"] for r in g if r not in S)))
say("one colour, unknown, not a season", names(r for r in R if r["frame"] == "one colour" and r["source"] == "unknown" and r not in S))
print("\n3. SOURCE, LENGTH AND ORDER")
for k in [k for k in ("picture", "3D points", "3D faces", "text", "colour chart", "3D slices") if any(r["source"] == k for r in R)]: g = [r for r in R if r["source"] == k]; say(k, len(g), "| orders", dict(C(r["order"] for r in g)), "| from", min(r["date"] for r in g), "to", max(r["date"] for r in g), "|", names(r for r in g if r not in S))
sized = [r for r in R if r["width"] and r["height"] and r["source"] == "picture"]; say("pictures with width and height", len(sized), "| square", len(q := [r for r in sized if r["width"] == r["height"]]), names(q), "| proven", len([r for r in sized if r["size_sure"] == "proven"]), "square among proven", len([r for r in q if r["size_sure"] == "proven"]), "| not square", names(r for r in sized if r not in q))
for t, g in (("accepted and OT", A + O), ("disputed", D)): z = [r for r in g if r in sized]; say("  ", t, len(z), "square", len([r for r in z if r in q]))
print("\n4. SPEED")
for t, g in (("accepted", A), ("OT", O), ("disputed", D)): m = [r for r in g if r["made_fps"]]; say(t, "speed known", len(m), dict(C(f"{r['made_fps']} saved at {r['saved_fps']}" for r in m)), "| 25 saved at 30:", names(r for r in m if (r["made_fps"], r["saved_fps"]) == ("25", "30")), "| made above 30:", names(r for r in m if float(r["made_fps"]) > 30))
say("saved speeds", {t: dict(C(r["saved_fps"] for r in g)) for t, g in (("accepted without seasons", W), ("seasons", S), ("OT", O), ("disputed", D))})
print("\n5. DOTS")
for t, g in (("accepted to 5 Feb 2016", [r for r in A if r["date"] < "2016-02-06"]), ("accepted after", [r for r in A if r["date"] >= "2016-02-06"]), ("OT", O), ("disputed", D)): m = [r for r in g if r["dots"]]; say(t, len(m), dict(C(r["dots"] for r in m)), "| none:", names(r for r in m if r["dots"] == "none"), "| means", *(f"{k}: {min(v)} to {max(v)}" for k in sorted({r["dots"] for r in m}) if (v := [float(r["dots_mean"]) for r in m if r["dots"] == k]) and k != "none"))
print("\n6. SECOND LAYER"); say("two pictures", names(r for r in R if r["layer"].startswith("two pictures"))); say("none found", len([r for r in R if "none found" in r["layer"]]), "| disputed with a layer", names(r for r in D if r["layer"] and "none found" not in r["layer"]), "| disputed looked at", len([r for r in D if r["layer"]]))
say("words in the corner", names(r for r in R if "words" in r["layer"]))
print("\n7. SOUND")
for k in ("voice", "handshake", "text", "file", "static", "music", "speech", "samples", "DEPTH recording", "unidentified", "silence", "no soundtrack"):
    g = [r for r in R if has(r, k)]; say(k, len(g), "| seasons", len([r for r in g if r in S]), "| first", min(r["date"] for r in g), "last", max(r["date"] for r in g), "|", {t: len([r for r in g if r in h]) for t, h in (("accepted", A), ("OT", O), ("disputed", D))}, "|", names(r for r in g if r not in S))
say("only unidentified", len([r for r in R if r["sound"] == "unidentified"]), "| any sound known", len([r for r in R if r["sound"] and r["sound"] != "unidentified"]))
say("both source and sound unknown", names(r for r in R if r["source"] == "unknown" and r["sound"] == "unidentified"))
print("sound against source, without seasons:"); 
for k in ("picture", "3D points", "3D faces", "text", "colour chart", "unknown"): say("  ", k, dict(C(x for r in R if r["source"] == k and r not in S for x in r["sound"].split("; "))))
say("voice rows in one colour or still, one clip per pixel", len([r for r in R if has(r, "voice") and r["frame"] == "one colour" and int(r["videos_n"]) >= 3]), "| other voice rows", names(r for r in R if has(r, "voice") and not (r["frame"] == "one colour" and int(r["videos_n"]) >= 3)))
say("rate not 44,100", names(r for r in R if r["sound_rate"] not in ("", "44100")))
hz = [r for r in R if r["sound_99_high"]]; say("99% below 1,000 Hz in every file measured", len([r for r in hz if int(r["sound_99_high"]) < 1000]), "of", len(hz))
print("\n8. PICTURE SHORTER THAN SOUND"); 
g = [(r["name"], r["picture_s"], r["length_s"]) for r in R if r["picture_s"] and float(r["length_s"].split(" to ")[0]) - float(r["picture_s"].split(" to ")[-1]) > 5]; say("by more than 5 s in every video", g)
print("\n9. SHARING"); say("picture shared", names(r for r in R if r["picture_shared"])); say("picture shared, without seasons", {t: len([r for r in g if r["picture_shared"]]) for t, g in (("accepted", W), ("OT", O), ("disputed", D))}); say("sound shared, without seasons", {t: len([r for r in g if r["sound_shared"] not in ("", "none known")]) for t, g in (("accepted", W), ("OT", O), ("disputed", D))}, names(r for r in R if r not in S and r["sound_shared"] not in ("", "none known")))
print("\n10. BY YEAR (first posting)")
for y in "2015 2016 2017 2018 2019".split(): g = [r for r in R if r["date"][:4] == y]; say(y, len(g), "rows |", {k: len([r for r in g if r["source"] == k]) for k in ("picture", "3D points", "3D faces", "text", "unknown")}, "| voice", len([r for r in g if has(r, "voice")]), "| one video per pixel", len([r for r in g if r["frame"] == "one colour" and int(r["videos_n"]) >= 3 and r["length_s"] and float(r["length_s"].split(" to ")[0]) < 7]))
print("\n12. FIGURES USED IN THE TEXT")
clip = [r for r in R if r["frame"] == "one colour" and int(r["videos_n"]) >= 3 and r["length_s"] and float(r["length_s"].split(" to ")[0]) < 7]
say("series of clips under 7 s", len(clip), "with the voice", len([r for r in clip if has(r, "voice")]), "| without", names(r for r in clip if not has(r, "voice")), "| last", max(r["date"] for r in clip))
flat = [r for r in R if r["frame"] in ("one colour", "bars") and r["frame_size"]]; own = [r for r in R if r["frame"] in ("still", "pattern") and r["frame_size"]]
say("one colour or bars", len(flat), "50 x 50:", len([r for r in flat if r["frame_size"] == "50 x 50"]), "| still or pattern", len(own), "50 x 50:", len([r for r in own if r["frame_size"] == "50 x 50"]), "| last other size", max(r["date"] for r in own if r["frame_size"] != "50 x 50"))
say("pattern: picture length", sorted(float(r["picture_s"]) for r in R if r["frame"] == "pattern"))
late = [r for r in A + O if r["made_fps"] and r["date"] >= "2016-11-01"]; early = [r for r in A if r["made_fps"] and r["date"] < "2016-11-01"]
say("speeds, accepted and OT: before Nov 2016", [(r["name"], r["made_fps"]) for r in early], "| from Nov 2016", [(r["name"], r["made_fps"]) for r in late])
say("own colour long videos after Nov 2016 with 25 at 30", len([r for r in late if r["made_fps"] == "25"]), "of", len(late))
say("voice after June 2016", names(r for r in R if has(r, "voice") and r["date"] > "2016-06-01"))
say("source known, one colour or bars or four colours", len([r for r in R if r["frame"] in ("one colour", "bars", "four colours") and r["source"] not in ("", "unknown")]), "of", len([r for r in R if r["frame"] in ("one colour", "bars", "four colours")]), "| still or pattern", len([r for r in R if r["frame"] in ("still", "pattern") and r["source"] not in ("", "unknown")]), "of", len([r for r in R if r["frame"] in ("still", "pattern")]))
say("source certainty", dict(C((r["source_sure"]) for r in R if r["source"] not in ("", "unknown"))))
print("\n11. EMPTY CELLS")
say("filled", {k: len([r for r in R if r[k]]) for k in R[0]})
