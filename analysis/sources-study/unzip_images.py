"""Take only the pictures out of a zip, under plain numbered names. usage: unzip_images.py file.zip outdir(new)"""
import sys,zipfile,pathlib
o=pathlib.Path(sys.argv[2]); o.mkdir(parents=True); z=zipfile.ZipFile(sys.argv[1]); n=0
with open(o/'names.tsv','w') as f:
    for i in z.infolist():
        if i.filename.lower().endswith(('.tiff','.tif','.png','.jpg','.bmp','.pgm','.ppm')) and i.file_size<3e7: (o/f'{n:03d}').write_bytes(z.read(i)); f.write(f'{n:03d}\t{i.filename!r}\n'); n+=1
print(sys.argv[1],n)
