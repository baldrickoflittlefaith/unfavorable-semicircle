#!/bin/bash
# A made grid video in narrow range, for colour_pixels.py.   bash analysis/mnat-round15/colour_control.sh WORK PYTHON
W=$1; "$2" -B - "$W/grid.rgb" <<'P'
import sys,numpy as np; from PIL import Image; r=np.random.default_rng(0); out=[]
for _ in range(50):
    g=np.where(r.random((5,5,1))<.5,0,r.integers(0,2,(5,5,3))*255).astype(np.uint8); f=np.asarray(Image.fromarray(np.kron(g,np.ones((16,16,1),np.uint8))).resize((16,16),Image.BOX)); out+=[f]*int(r.integers(30,210))
np.concatenate(out).tofile(sys.argv[1])
P
F="-nostdin -v error -y -f rawvideo -pix_fmt rgb24 -s 16x16 -r 30 -i $W/grid.rgb -pix_fmt yuv420p"
nice ffmpeg $F -c:v libvpx -b:v 16k -threads 1 "$W/grid.webm" </dev/null; nice ffmpeg $F -c:v libx264 -crf 30 -threads 1 "$W/grid.mp4" </dev/null
"$2" -B analysis/mnat-round15/colour_pixels.py "MADE GRID, narrow range, VP8=$W/grid.webm" "MADE GRID, narrow range, H.264=$W/grid.mp4"
