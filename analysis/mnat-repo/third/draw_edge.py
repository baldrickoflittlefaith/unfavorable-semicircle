"""FORM's right edge enlarged: rows 40 to 109, last 100 columns, by BT.601. Use: python3 draw_edge.py FOLDER (numpy and Pillow)"""
import sys,numpy as np; from PIL import Image
i=np.load(sys.argv[1]+"/form-picture.npy")[40:110,-100:]; Y=(i[...,0]-16)*255/219;u=(i[...,1]-128)*255/224;v=(i[...,2]-128)*255/224
Image.fromarray(np.stack([Y+1.402*v,Y-.344136*u-.714136*v,Y+1.772*u],-1).clip(0,255).astype("u1")).resize((1000,700),0).save("form-edge.png")
