"""One clip of each BRINE place from the joined sound. Only the level is set (the same loudness for all). PYTHON -B clips.py WORK"""
from lib import *; Z = np.load(pathlib.Path(sys.argv[1])/"places.npz"); (H/"clips").mkdir(exist_ok=True)
for p, (n, on, off) in PL.items():
    a, o0, o1, t0, g = Z[f"{p}/grid"]; y = Z[f"{p}/joined"][int(o0-.25*R):int(o1+.25*R)].astype("f8"); y *= 10**(-20/20)/np.sqrt((y**2).mean()); pk = np.abs(y).max(); print(f"BRINE-{n}-at-{int(on//60)}m{int(on%60):02d}s.mp3  {len(y)/R:.2f} s, peak {20*np.log10(pk):.1f} dB"); assert pk < 1
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(R), "-ac", "1", "-i", "-", "-map_metadata", "-1", "-b:a", "128k", str(H/"clips"/f"BRINE-{n}-at-{int(on//60)}m{int(on%60):02d}s.mp3")], input=y.astype("<f4").tobytes(), check=True)
