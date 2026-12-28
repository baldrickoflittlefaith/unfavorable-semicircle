"""search.py unchanged, on the files of vad.txt with speech in half or more. PYTHON -B c2.py ; results in c2out"""
import sys; from pathlib import Path; sys.path.insert(0, "analysis/voice-speeds")
import search
D = Path(__file__).parent; R = "sources/"; f = sorted(Path(R + "discord-mnat").glob("0[1-5]*.mp4")) + [Path(R + "web-finds/youtube-feb2016-coverage/3TwWqsNZkqc.mkv")]
(D / "analysis/voice-speeds").mkdir(parents=True, exist_ok=True); (D / "analysis/voice-speeds/sounds.tsv").write_text("id\n" + "".join(f"{p.name[:2]}\t0\t0\tM\t{p}\n" for p in f)); (D / "c2list.txt").write_text("".join(f"{p.name[:2]} M\n" for p in f))
search.ROOT = D; sys.argv = ["search.py", "cuda", str(D / "c2list.txt"), str(D / "c2out")]; search.main()
