"""files.py : where the program files lie (temporary folder of the project's older tests; set LOCKJOINT to it). Names are public file names; nothing inside the files is printed."""
import os
O = os.environ.get("LOCKJOINT", "."); U = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "sources/reference-files")
hs = lambda b: f"{O}/lockico/hs/{b}.exe"; gx = lambda k: f"{O}/lockright/pk/{k}/gamex86.dll"; qt = lambda k: f"{O}/brine-rows/dl/qtmore/Qt5{k}.dll"
F = {"Hearthstone 9166": hs(9166), "Hearthstone 8834": hs(8834), "Hearthstone 8416": hs(8416), "Hearthstone 9554": hs(9554), "Hearthstone 7234": hs(7234), "Hearthstone 5834": hs(5834), "Hearthstone 4944": hs(4944), "Unity player": f"{U}/unity/unpacked/player_win.exe",
     "DOOM3 1.3.1": f"{O}/lockright/work/DOOM3.exe", "DOOM3Ded 1.3.1": f"{O}/lockright/work/DOOM3Ded.exe", "node": f"{O}/brine-rows/dl/node/node.exe", "jfxwebkit 8u51": f"{O}/mnat-jfx/lib/8u51-x64.dll", "jfxwebkit 8u25": f"{O}/mnat-jfx/lib/8u25-x64.dll",
     "CNC3": f"{U}/cnc3/unpacked/CNC3.exe", **{f"gamex86 {k}": gx(k) for k in ("1", "12", "104", "114", "122", "132")}, **{f"Qt5{k}": qt(k) for k in ("Core", "Gui", "Qml", "Quick", "Widgets")}}
