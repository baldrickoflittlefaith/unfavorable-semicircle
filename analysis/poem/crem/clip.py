"""clip.py CREM.webm OUT.wav : the first 42 s, both channels mixed, below 300 Hz cut, steady noise reduced, natural speed (one of the 90 treatments, unchanged)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from emit import sound,treat; import soundfile as sf
sf.write(sys.argv[2],treat(sound(sys.argv[1],0,42),"mix",1,"hp300",1).numpy(),16000)
