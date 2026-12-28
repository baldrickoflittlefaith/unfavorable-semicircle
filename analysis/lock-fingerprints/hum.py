"""A pure tone holds no file. How many UTF-32 marks does one minute give, cut as tukkek cut LOCK (480 values a second, 0.4)?
  python3 -I -B hum.py > hum.txt"""
import numpy as np
for f in (2, 5, 8, 10, 13, 15, 20, 50):
    b = (.5 - np.sin(2 * np.pi * f * np.arange(28800) / 480 + .1) / 2 >= .4).astype(np.uint8).tobytes(); n = 0; i = b.find(b"\1" * 15 + b"\0" * 17)
    while i >= 0: n += 1; i = b.find(b"\1" * 15 + b"\0" * 17, i + 1)
    print(f"{f} waves a second: {60 * f} waves, {n} UTF-32 marks")
