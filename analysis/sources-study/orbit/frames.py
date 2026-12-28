"""Take N evenly spaced frames from each downloaded video. usage: frames.py viddir framedir N     needs ffmpeg/ffprobe
Writes framedir/<group>/NNN_<video id>_<k>.png and framedir/frames.tsv (file, video id, seconds)."""
import sys,subprocess,pathlib
V,F,N=pathlib.Path(sys.argv[1]),pathlib.Path(sys.argv[2]),int(sys.argv[3]); F.mkdir(parents=True,exist_ok=True); rows=[]
for g in sorted(p for p in V.iterdir() if p.is_dir()):
    (F/g.name).mkdir(exist_ok=True)
    for i,v in enumerate(sorted(x for x in g.iterdir() if x.suffix in('.mp4','.webm'))):
        d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(v.resolve())],capture_output=True,text=True).stdout)
        for k in range(N):
            t=d*(k+.5)/N; o=F/g.name/f'{i:03d}_{v.stem}_{k:02d}.png'
            if not o.exists(): subprocess.run(['ffmpeg','-v','error','-y','-threads','1','-ss',f'{t:.2f}','-i',str(v.resolve()),'-frames:v','1',str(o.resolve())])
            if o.exists(): rows.append(f'{g.name}/{o.name}\t{v.stem}\t{t:.2f}\n')
(F/'frames.tsv').write_text(''.join(rows)); keep={r.split('\t')[0] for r in rows}
for p in F.glob('*/*.png'):
    if str(p.relative_to(F)) not in keep: p.unlink()      # left over from an earlier, partial run
print(len(rows),'frames')
