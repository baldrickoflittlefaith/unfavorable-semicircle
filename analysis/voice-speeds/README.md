# The usual voice at other speeds

Question: does the usual speaking voice say something in one of the long soundtracks at a speed other than normal, from a quarter to double?

**Result.** No new word in the 164 soundtracks with sound (171.5 hours). The voice was found only where it was known, at normal speed. One weak match in a joined copy of DEPTH was rejected by a further test. Of 100 words laid by us into real soundtracks, 91 were found at equal loudness and 80 at 6 dB below.

- `CHECKS.txt`: rule, gate, limit and criteria, written before the search; changes, faults and results after it
- `voice.py`: the 36 characters laid along a sound at any speed
- `plant.py`, `judge.py`, `gate.txt`: the planted words, all made by us, and how many were found
- `backward.py`, `limit.py`, `limit.txt`: chance windows with the characters played backward, and the limit set from them
- `sounds.tsv`, `order.txt`: the soundtracks, and the order of the search (id, side, name)
- `search.py`, `hits.py`, `hits.txt`, `results.tsv`: the search; every hit; the highest value of each soundtrack. A dash: no value of 0.45 was reached at two neighboring speeds (0.3 in the first 87)
- `controls.py`, `controls.txt`: the five soundtracks with known words, near normal speed
- `first-part/`: the results when 146 soundtracks had been searched, and what was not yet reached
- `depth-match/`: the further test of the match in DEPTH. Its comparison with other speech used five recordings that are not published
- `card_free.sh`: waits until the graphics card has been empty for five minutes
- `commands.txt`, `entry.txt`, `sentences.txt`, `coverage-rows.tsv`: for the wiki
