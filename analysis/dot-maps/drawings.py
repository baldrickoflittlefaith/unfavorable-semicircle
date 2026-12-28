# The drawings hidden in made videos. The first four are those of the first look at the method and serve as practice only; the eight of the gate were drawn after the rule was written.
import numpy as np
from PIL import Image, ImageDraw, ImageFont
B = '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf'
def drawing(n):
    im = Image.new('L', (50, 50)); d = ImageDraw.Draw(im); f = lambda s: ImageFont.truetype(B, s); w = dict(fill=255, width=2)
    if n == 'old-look': d.text((6, 8), 'LOOK', fill=255, font=f(14)); d.line((5, 40, 45, 34), **w)
    elif n == 'old-circle': d.ellipse((10, 10, 40, 40), outline=255, width=2); d.line((10, 25, 40, 25), **w)
    elif n == 'old-nohi': d.text((9, 4), 'NO', fill=255, font=f(18)); d.text((5, 26), 'HI', fill=255, font=f(18))
    elif n == 'old-arrow': d.line((8, 42, 42, 8), fill=255, width=3); d.line((26, 8, 42, 8, 42, 24), fill=255, width=3)
    elif n == 'word-may': d.text((3, 14), 'MAY', fill=255, font=f(19))
    elif n == 'word-see-you': d.text((8, 5), 'SEE', fill=255, font=f(15)); d.text((6, 27), 'YOU', fill=255, font=f(15))
    elif n == 'word-lost': d.text((4, 17), 'LOST', fill=255, font=f(15))
    elif n == 'number-27': d.text((9, 9), '27', fill=255, font=f(25))
    elif n == 'house': d.line((9, 24, 25, 8, 41, 24), **w); d.rectangle((13, 24, 37, 42), outline=255, width=2); d.rectangle((22, 31, 28, 42), outline=255, width=1)
    elif n == 'star':
        p = [(25 + 19 * np.sin(4 * np.pi * k / 5), 26 - 19 * np.cos(4 * np.pi * k / 5)) for k in range(6)]; d.line(p, **w)
    elif n == 'spiral': d.line([(25 + a * 1.35 * np.cos(a), 25 + a * 1.35 * np.sin(a)) for a in np.linspace(1, 14, 160)], **w)
    elif n == 'face': d.ellipse((6, 6, 43, 43), outline=255, width=2); d.ellipse((16, 17, 20, 21), fill=255); d.ellipse((29, 17, 33, 21), fill=255); d.arc((15, 20, 34, 36), 20, 160, fill=255, width=2)
    else: raise ValueError(n)
    return (np.array(im) > 128).ravel()
