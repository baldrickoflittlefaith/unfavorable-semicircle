"""Draws the six frames of one face with its numbered corners (corners.png), from two parts of the drawing analysis/how-made-page/shape.png.
The face is one of CULLET, whose corners are large enough to be drawn; LOCUS lists its corners in the same order.
Run from the project's top folder: python3 -B analysis/locus-page/corners.py"""
from PIL import Image
drawing = Image.open("analysis/how-made-page/shape.png").convert("RGB")
frames, face = drawing.crop((0, 0, 1000, 312)), drawing.crop((0, 392, 400, 725))
out = Image.new("RGB", (1000, frames.height + face.height), drawing.getpixel((2, 2)))
out.paste(frames, (0, 0)); out.paste(face, (300, frames.height))
out.save("analysis/locus-page/corners.png", optimize=True)
