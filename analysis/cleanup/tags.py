"""The tags of every page, by tag. "python3 tags.py" compares this list with the pages, "python3 tags.py write" puts it into their tags: lines (no other line is changed)."""
import re, sys, pathlib, collections, yaml
P = pathlib.Path(__file__).resolve().parents[2] / "wiki/pages"
T = {
"LOCK picture": "lock relock lock-family had-the-originals our-fakes how-it-was-made june-2022",
"BRILL picture": "brill brill-49999 brine n-brill numbered-second-channel april-10 nil brill-family had-the-originals june-2022 our-fakes",
"HARVEST picture": "harvest depth harvest-family",
"one pixel per clip": "original-series original-series-seasons season-7 season-16 season-17 first-channel brill n-brill brill-family el ria lee april-10 nil cab mul depth twitter clip-wall missing-videos test-log-original",
"one pixel per frame": "lock relock lock-family brill-49999 brill-family brine numbered-second-channel bring broad brother clean fend fond golden harvest harvest-family jalvinsach rapid moth 574016 cfo coef gen loyal node port run form fmi second strand revi bering how-it-was-made composites making-composites true-sizes decoding",
"picture from bars": "belt rate sn-brother stabilitory-newing",
"stacked frames": "crimp redloc hull",
"3D shape": "breadth cullet diagonal dual fend fond locus point root slim stem 3d-composites decoding findings-pictures ledger-pictures test-log-colours",
"two pictures in one": "fond golden harvest composites test-log-dots making-details",
"edges that join": "brother redloc cfo composites",
"text in a picture": "golden harvest words-found",
"text in colors": "azo neo diff node port run hidden-text words-found test-log-colours video-scopes",
"still picture": "or brill-b sern max-tend zufcho holdout reset-strange-yd sqen",
"moving picture": "per delock redloc crimp recover lanyard hull upright wingset retio love lone crem quot belt rate sn-brother stabilitory-newing",
"speech": "crem zufcho words-found test-log-sound sern brill delock lock-sound lock nameless original-series-seasons original-series season-16 season-17 season-7 test-log-letters brill-49999 harvest-sound harvest max-tend n-brill redloc letters missing-repeats unknown-voice april-10 el lee nil point ria",
"the voice": "original-series original-series-seasons season-7 season-16 season-17 nameless lock lock-sound delock redloc brill brill-49999 n-brill max-tend zufcho harvest harvest-sound sern el ria lee april-10 nil point letters unknown-voice missing-repeats test-log-letters",
"known song": "delock redloc harvest harvest-sound retio loyal lock-family original-series original-series-seasons references",
"text in the sound": "quot fend fond max-tend clean dual cullet crimp holdout reset-strange-yd cab mul sequence text-in-sound poem poem-extraction words-found dc-offset decoding test-log-sound",
"computer file as sound": "lock lock-sound season-15-files original-series original-series-seasons brill-49999 relock brine numbered-second-channel harvest harvest-sound slim slim-sound locus root golden hull broad holdout reset-strange-yd belt rate sn-brother form audio-composites references how-it-was-made findings-sound test-log-files decoding making-details programs",
"game file": "season-15-files brill-49999 hull holdout belt rate stabilitory-newing audio-composites programs findings-sound test-log-files lock-sound lock references locus decoding how-it-was-made making-details",
"the poem": "poem poem-extraction fend fond max-tend holdout reset-strange-yd crem text-in-sound test-log-sound words-found decoding",
"handshake": "handshake zufcho lone harvest harvest-sound jalvinsach rapid moth fold dual run cab mul sequence 574016 depth ddr-done test-log-soundtracks",
"static": "cab mul sequence",
"sound used again": "delock redloc lock-family harvest harvest-sound slim slim-sound original-series season-15-files brill-49999 hull brine numbered-second-channel depth 574016 holdout reset-strange-yd locus root cab mul sequence fend fond max-tend belt rate sn-brother sqen test-log-soundtracks",
"sound not explained": "per wingset lone limit sqen jalvinsach recover brother rapid fold upright diagonal moth lanyard bring 574016 depth ddr-done second strand revi port run node coef neo diff gen ledger-sound",
"silent": "azo cfo brill-b or breadth stem fmi",
"Blender": "breadth stem locus moth fend fond slim cullet point 3d-composites programs findings-pictures test-log-colours harvest",
"chosen at random": "el ria lee nil point cab mul sequence depth letters posting-machine programs test-log-letters names-and-numbers",
"found by the community": "twitter stabilitory-newing sn-brother cfo fond brill-49999 moth hidden-text lock-family april-10 depth original-series investigation tried google-plus coef gen loyal node port run brill delock lock-sound lock 3d-composites composites video-scopes breadth brine crimp diagonal dual golden harvest jalvinsach locus n-brill numbered-second-channel rapid redloc relock retio upright audio-composites handshake season-15-files unknown-voice belt rate cab mul sequence tweets-2017",
"found by this project": "hull findings findings-pictures findings-sound poem-extraction poem posting-machine azo cullet diff neo port root run hidden-text text-in-sound lock-sound quot season-16 season-7 new-pictures clean crem crimp dual fend golden harvest-sound holdout jalvinsach locus moth numbered-second-channel reset-strange-yd slim-sound slim sqen stem season-15-files cab mul point revi sequence",
"in the 2022 answers": "astrology exploits names-and-numbers theories second-channel ot-channel poem cullet loyal brill-family harvest-family lock-family brill delock lock original-series-seasons original-series references composites test-log-letters brine bring broad brother diagonal dual fold fond golden harvest jalvinsach moth redloc relock slim sqen belt rate stabilitory-newing history making-details depth nil",
"lost videos": "el ria lee nil point depth cab mul brill second strand sern zoro missing-videos archives downloading channels twitter first-channel test-log-sizes n-brill",
"disputed author": "third-channel azo cfo coef diff form gen neo node port root run sern zoro hidden-text fmi second strand revi ddr-done tweets-2017 twitter channels",
"accounts": "first-channel second-channel twitter stabilitory-newing ot-channel third-channel channels google-plus tweets-2017 june-2022 copycats answers had-the-originals reset-strange-yd",
"creator's words": "answers answers-tested google-plus june-2022 had-the-originals",
"copies and fakes": "copycats bering our-fakes had-the-originals channels making-composites",
"dates": "history timeline timeline-viewer investigation posting-machine first-channel credits second-channel",
"method": "composites making-composites 3d-composites true-sizes missing-videos video-scopes audio-composites poem-extraction slim-sound text-in-sound decoding how-it-was-made making-details repeat how-we-work sound-searches reconcile test-log test-log-colours test-log-dots test-log-files test-log-letters test-log-original test-log-pictures test-log-single-videos test-log-sizes test-log-sound test-log-soundtracks hidden-text downloading",
"tables and lists": "series compared coverage soundtracks words-found findings findings-pictures findings-sound ledger ledger-pictures ledger-sound channels timeline files credits composite-gallery original-series-seasons downloading archives failed-attempts tried test-log sound-searches new-pictures words reconcile videos",
"interactive": "clip-wall composite-gallery timeline-viewer sound-viewer tools decoding compared what-is-this coverage files second-channel audio-composites soundtracks videos",
}
files = {f.stem: f for f in P.rglob("*.md") if f.read_text(encoding="utf-8").startswith("---\n")}
def head(f): return yaml.safe_load(f.read_text(encoding="utf-8").split("---\n", 2)[1])
now = {n: head(f).get("tags") or [] for n, f in files.items()}
new = {n: [] for n in files}
for t, names in T.items():
    names = names.split()
    for n in files:
        if n in names:
            new[n].append(t)
    if lost := [n for n in names if n not in files]:
        print("NO SUCH PAGE", t, lost)
if __name__ == "__main__":
    if sys.argv[1:] == ["write"]:
        for n, f in files.items():
            if new[n] == now[n]:
                continue
            _, h, body = f.read_text(encoding="utf-8").split("---\n", 2)
            line = f"tags: [{', '.join(new[n])}]\n" if new[n] else ""
            if re.search(r"^tags:.*\n", h, re.M):
                h = re.sub(r"^tags:.*\n", lambda m: line, h, count=1, flags=re.M)
            else:
                h = re.sub(r"^(title:.*\n)", lambda m: m[1] + line, h, count=1, flags=re.M)
            f.write_text(f"---\n{h}---\n{body}", encoding="utf-8")
    c = collections.Counter(t for ts in new.values() for t in ts)
    for t in T:
        print(f"{c[t]:3} {t}")
    print(len(files), "pages; tags to a page:", sorted(collections.Counter(map(len, new.values())).items()), "none:", [n for n in files if not new[n]], "one:", [n for n in files if len(new[n]) == 1])
