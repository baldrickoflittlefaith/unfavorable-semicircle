# The unchanged shape-views/layered.py, given DUAL's raw colours.   usage: python layered.py > layered.txt
import sys,runpy; sys.path[:0]=["analysis/dual-raw","analysis/shape-views"]
import shapes,rawdual; shapes.S["dual"]=lambda:rawdual.P.astype(float); sys.argv=["layered.py","dual"]; runpy.run_path("analysis/shape-views/layered.py",run_name="__main__")
