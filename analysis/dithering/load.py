"Panels as uint8 arrays. Run from the project folder."
import numpy as np
from PIL import Image
G=np.asarray(Image.open("sources/community-wiki/docs/june_22_GOLDEN_version.png").convert("RGB"))
O="viewer/composites/one-offs/"
r=lambda n,w,h:np.fromfile(O+n+".rgb",np.uint8).reshape(-1,3)[:w*h].reshape(h,w,3)
H=r("harvest",750,700);J=r("jalvinsach",500,500);R=r("rapid",500,500)
H7=H[:,np.arange(750)%15!=8]   # copies out: 700 x 700
P={"GOLDEN TL":G[0:376,0:384],"GOLDEN TR":G[0:376,386:769],"GOLDEN BL":G[386:674,0:384],"GOLDEN BR":G[386:674,386:769],"GOLDEN strip":G[676:769],
"HARVEST TL odd":H7[3:320:2,0:373],"HARVEST TL even":H7[2:320:2,0:373],"HARVEST TR":H7[2:288,376:700],"HARVEST bottom":H7[330:626,0:631],"HARVEST bottom right":H7[330:626,633:700],"JALVINSACH":J[4:500],"RAPID":R[4:500]}
