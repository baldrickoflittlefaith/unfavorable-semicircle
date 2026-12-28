"""JALVINSACH as one picture of 1,000 x 250.   python3 -B analysis/harvest-marks/jalvinsach_picture.py
jalvinsach-1000x250.png: the frames as they are, colours doubled in brightness. jalvinsach-smooth.png: brightness of the dots, averaged over 9 x 9 pixels, each pixel drawn as 1 x 2."""
import numpy as np,glob
from PIL import Image
from numpy.lib.stride_tricks import sliding_window_view as w
a=np.fromfile(glob.glob('viewer/composites/**/jalvinsach*.rgb',recursive=True)[0],np.uint8).reshape(250,1000,3)
Image.fromarray(np.clip(a.astype(int)*2,0,255).astype(np.uint8)).save('analysis/harvest-marks/jalvinsach-1000x250.png')
v=w(np.pad(a.max(2).astype(float),4,mode='edge'),(9,9)).mean((2,3)); lo,hi=np.percentile(v[6:],[1,99.7]); Image.fromarray((np.clip((v-lo)/(hi-lo),0,1)*255).astype(np.uint8)).resize((1000,500),0).save('analysis/harvest-marks/jalvinsach-smooth.png')
