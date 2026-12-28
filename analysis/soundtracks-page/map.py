"""Draws sound-map.png beside this script: the map of analysis/diagrams-sound/sound_map.py, with these additions:
the line from HARVEST to the song (analysis/harvest-elsewhere/), JALVINSACH's slowed handshake (analysis/jalvinsach-layers/), ⊕RATE beside ⊕BROTHER 16 (analysis/speed-matches/),
SLIM 1 and 3 with a piece of HARVEST (the page slim) and season 21 with stretched pieces of DELOCK (test-log-soundtracks),
and another heading for the pairs, since HOLDOUT and RESET STRANGE YD are now known to spell the poem (analysis/holdout-page/).
Run from the project folder: nice python3 -B analysis/soundtracks-page/map.py"""
s = open("analysis/diagrams-sound/sound_map.py", encoding="utf-8").read()
def put(a, b):
    global s
    assert s.count(a) == 1, a; s = s.replace(a, b)
put('W, H = 10, 17.2', 'W, H = 10, 19.6')
put('(640, 400, "MOTH")', '(640, 385, "MOTH,\\nJALVINSACH")')
put('"Pairs with no known link to the rest"', '"Further pairs"')
put('(1682, "⊕BROTHER", CHANGED, "⊕BELT")', '(1682, "⊕BROTHER 32", CHANGED, "⊕BELT"), (1761, "⊕BROTHER 16", CHANGED, "⊕RATE"), (1840, "HARVEST", PIECE, "SLIM 1 and 3"), (1919, "DELOCK", CHANGED, "Season 21")')
put('fig.savefig(O + "sound-map.png", dpi=100)', 'join((460, 590), M, CHANGED); fig.savefig("analysis/soundtracks-page/sound-map.png", dpi=100)')
exec(s)
