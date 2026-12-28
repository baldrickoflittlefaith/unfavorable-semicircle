"""Looks at seven reuploads found on YouTube that are not listed with the originals (wiki page "Downloading the videos").
Run from the project folder: python3 -B analysis/unlisted-reuploads/compare.py > analysis/unlisted-reuploads/compare.txt
Needs ffmpeg and numpy. Reads only local files, makes no request to any site."""
import glob, re, subprocess
import numpy as np

R = 'sources/web-finds/youtube-reuploads/'
S = 'sources/web-finds/youtube-stabilitory-newing-reupload/'
FILES = [('LAN 46', R + 'dlF3CK1TgOM.mkv'), ('WHR 27', R + 'eMac1rb_sY4.mkv'), ('XR 44', R + 'uyC9p_vEv1E.mkv'),
         ('BRILL 50100', R + 'AxUNUKdJ1eI.mkv'), ('unfavorable semicircle', R + 'LktOEvuf53c.webm'),
         ('TULLY', S + 'WDrP-kR5mFE.webm'), ('230511', S + 'l0UKrcynyKY.mp4')]


def frames(path):
    w, h = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                    '-of', 'csv=p=0:s=x', path], capture_output=True, text=True).stdout.strip().split('x')[:2])
    small = '' if w <= 128 else ',scale=128:-2:flags=area'
    if small:
        w, h = 128, round(h * 128 / w / 2) * 2
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-vf', 'format=rgb24' + small, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3).astype(float)


def loudest(path):
    err = subprocess.run(['ffmpeg', '-hide_banner', '-i', path, '-vn', '-af', 'volumedetect', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = re.search(r'max_volume: (\S+) dB', err)
    return m.group(1) if m else 'no sound track'


for name, path in FILES:
    f = frames(path)
    print(f'{name}: {len(f)} frames, brightest value {f.max():.0f}, mean {f.mean():.1f}, loudest sample {loudest(path)} dB')

print('\nBRILL 50000 to 50099, the 99 clips of the archive of 2019')
clips = sorted(glob.glob('archive-org/unfavorablesemicircle_201912/youtube2/*BRILL 500[0-9][0-9]-*'))
loud = [loudest(c) for c in clips]
print(len(clips), 'clips; quietest maximum', min(float(x) for x in loud), 'dB')
levels = [np.median(frames(c)) for c in clips]
print('median brightness: lowest', min(levels), 'highest', max(levels), 'last five', levels[-5:])

print('\n230511 against the original in the archive of 2023')
old = glob.glob('archive-org/first-channel-clips/original/*230511-*.mp4')[0]
a, b = frames(old), frames(S + 'l0UKrcynyKY.mp4')
print('original:', a.shape, 'loudest', loudest(old), 'dB')
lit = b[len(b) // 2].max(2) > 20
rows, cols = np.where(lit.mean(1) > .2)[0], np.where(lit.mean(0) > .2)[0]
print('lit area of the copy: rows', rows[0], 'to', rows[-1], 'columns', cols[0], 'to', cols[-1])
c = b[len(b) // 2][rows[0]:rows[-1] + 1, cols[0]:cols[-1] + 1]
o = a[len(a) // 2]
print('middle colour: original', np.median(o, (0, 1)), 'copy', np.median(c, (0, 1)))
for tag, p in (('original', o), ('copy', c)):
    d = np.abs(p - np.median(p, (0, 1))).max(2)
    d = d[2:-2, 2:-2]
    y, x = np.unravel_index(d.argmax(), d.shape)
    print(f'strongest dot, {tag}: {(y + 2) / p.shape[0]:.2f} down, {(x + 2) / p.shape[1]:.2f} across')
