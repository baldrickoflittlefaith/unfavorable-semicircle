"""Find a small dark hole inside an overexposed (white) patch: the 'black sun'. usage: holes.py out.tsv framedir...
White = all of R,G,B >= 235 after a 3x3 median; the patch (holes filled) must be >= 400 px at 360 lines; hole = enclosed non-white region of
12-900 px whose darkest value is <= 110 and which is rounder than 1:2.2. Writes one row per hole: file, x, y, width, height, darkest value, patch area."""
import sys,glob,cv2,numpy as np
cv2.setNumThreads(1); n=0;w=open(sys.argv[1],'w'); white=0
for d in sys.argv[2:]:
    for f in sorted(glob.glob(d+'/[0-9]*')):
        im=cv2.imread(f); n+=1; k=360/min(im.shape[:2]); im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA) if k<1 else im
        g=cv2.medianBlur(im,3); m=(g.min(2)>=235).astype(np.uint8); c,h=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)[-2:]
        if h is None: continue
        big=[cv2.contourArea(q)>=400 and h[0][i][3]<0 for i,q in enumerate(c)]; white+=any(big)
        for i,q in enumerate(c):
            p=h[0][i][3]
            if p<0 or not big[p]: continue
            x,y,a,b=cv2.boundingRect(q); A=cv2.contourArea(q)
            if 12<=A<=900 and max(a,b)<2.2*min(a,b):
                v=im[y:y+b,x:x+a].max(2).min()
                if v<=110: w.write(f'{f}\t{x}\t{y}\t{a}\t{b}\t{v}\t{cv2.contourArea(c[p]):.0f}\n')
print(n,'frames,',white,'with a white patch')
