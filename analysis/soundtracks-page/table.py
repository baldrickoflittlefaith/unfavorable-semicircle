"""Makes the table on the wiki page "The soundtracks", and every count on that page. Run from the project folder:
  python3 -B analysis/soundtracks-page/table.py      writes table.html, counts.txt and measures-headed.tsv (measures.tsv with a first line of headings) beside this script
wiki/build.py puts table.html on the page (::catalog), with catalogue.css and catalogue.js, which make it sort and filter.
A line of a list below is one soundtrack or one group of videos with related soundtracks:
  page | name | videos | files | class | kinds | what is heard | what it is | certainty | same sound in | short clip to play | address in the sound viewer
"files" are the first video of each different sound file, by its address in measures.tsv (measure.py); lengths, times with sound, rates and pitches are taken from there.
For series of short clips, which are not in that file, it reads "=length; number of different sounds; rate, channels", from the pages named in the first field and formats.tsv.
"With sound" counts the seconds above -60 dB. "99% below" is the pitch under which 99% of the energy lies, in the louder channel where the two differ.
A recording is counted under every kind of its row. Recordings: files that same.txt or moth.txt shows to hold one recording are counted once, in the first line that has them.
Classes: E explained, P partly explained, U unexplained, S silent, N no copy held. The page defines them."""
import collections, html, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)) + "/"; ROOT = H + "../../"; e = lambda s: html.escape(s, quote=True)
M = {}
for l in open(H + "measures.tsv", encoding="utf-8"):
    v = l.rstrip("\n").split("\t"); M[v[0]] = v
S, O = "series/", "one-offs/"
fam = lambda name, L: " ".join(f"{name}{i}" for i in L)
BRINE = fam("brine/", [i for i in range(16) if i != 14]); LOCUS = fam(S + "locus-", (0, 1, 2, 3, 4, 6, 7, 8, 9, 13, 14, 15))
BROTHER = fam(S + "brother-", (0, 1, 2, 3, 5, 6, 9, 10, 13, 16, 17, 18, 19, 21, 23, 26, 30, 31))
SNB = fam("brother/", (0, 1, 2, 4, 5, 9, 13, 15, 32, 45, 48)); BELT = fam("belt/", (0, 1, 2, 4, 5, 6, 9, 14, 15, 16, 18, 19))
A = "analysis/"; P = A + "soundtracks-page/"; V = A + "voice-hunt/clips/"
T = {}
T["First channel"] = f"""
original-series|Seasons 2 to 11, 13, 14, 16 to 19, 24 and 25|45,931|=4 s, or 1:06; 1; 44,100, 1 or 2|E|Voice|A man says one letter or digit. In 749 videos he reads A to Z and 0 to 9|Pieces of [[unknown-voice|one recording of 67 seconds]]. The order of the characters looks random|Proven|BRILL, and six series on Twitter|{P}voice.mp3|clip/original-series/535348&f=0-8000
original-series|Seasons 1, 22 and 23|1,422|=4 s; 3; 44,100, 1 or 2|S|Silence|Nothing|Every sample is 0|Proven||||
original-series|Season 12|303|=4 to 7 s, some 1:56; 33; 44,100, 1|U|Unidentified|Knocks, scrapes and clicks|Not known. Some of the 33 files are different cuts of one recording|Unknown||{P}knocks.mp3|clip/original-series/66735
season-15-files|Season 15, the fire effect|21|=4 s; 1; 44,100, 2|E|Computer file|A harsh burst of 0.8 seconds|The file `Blueprint_Effect_Fire.uasset` of the Unreal game engine|Proven||{A}season-15-page/fire-noise-then-file.mp3|clip/original-series/917263&t=0&s=1&f=0-8000
season-15-files|Season 15, 14 other noises|287|=4 to 19 s; 14; 44,100, 1 or 2|P|Computer file|Harsh noise and buzzes|Five more Unreal files, five JPEG pictures (one of them twice) and two unidentified files (one of them twice), read in several number formats|Proven for 13 noises, very likely for ♐781246||{A}season-15-page/unreal-809259.mp3|clip/original-series/809259&f=0-24000
season-15-files|Season 15, the last 4 noises|98|=4 to 8 s; 4; 44,100, 1 or 2|U|Unidentified|A steady noise, a buzz, a smooth thump and one more noise|Not known. The buzz, ♐838362, is possibly a file. One noise was once an MP3, and another very likely|Unknown|||clip/original-series/199018
original-series|Season 20|173|=4 s; 27; 44,100, 2|E|Music|Fragments of distorted dance music|DELOCK cut into pieces of four seconds|Proven|DELOCK|{A}season20-odd-clip/clip-then-delock.mp3|clip/original-series/977844
original-series|Season 21|23|=4 s; 3; 44,100, 2|E|Music|Loud steady tones, three different ones|A fifth of a second of DELOCK, 10.7 to 10.9 seconds into it, stretched about 40 to 50 times into a drone|Proven (the place in DELOCK), very likely (the stretching)|DELOCK|{P}clip-season-21.mp3|clip/original-series/382728
original-series|♐400074|1|=4 s; 0; none|N|Not held|The saved copy has no sound track|Not known|Unknown||||
lock|LOCK|1|{O}lock|P|Computer file; Voice|Buzzes and rumble, and a man who says L, O, C, K|Left: the programs `Hearthstone.exe` and `DOOM3.exe`, mixed and played backward. Right: an unidentified file, played as GSM, the format of early mobile telephones|Very likely (both programs; that the right is a file), proven (pictures stored in the programs; the voice)|||one-offs/lock&t=26&s=10&ch=r&f=0-4000
or|OR|4|{O}or-101 {O}or-1601 {O}or-10001 {O}or-110001|S|Silence|Nothing|Every sample is 0|Proven||||
delock|DELOCK|1|{O}delock|E|Music; Voice|A dance band, overloaded, and a man who spells "am not H"|"Homesick", Bailey's Lucky Seven, 1922|Proven|REDLOC and HARVEST, slowed; season 20|{A}speed-matches/delock-then-redloc-sped-up-1.52.mp3|one-offs/delock&t=19&s=19&f=0-8000
nameless|The nameless video|1|{O}nameless|E|Voice|A man says 1, 0, X, 1, 0|The usual recording|Proven|||one-offs/nameless&f=0-4000
per|PER|1|{O}per|U|Unidentified|Gurgling|Not known. It is not a loop, and likely has 9,669 values a second|Unknown||{A}sound-pages/per.mp3|one-offs/per&f=0-4000
brill|BRILL|about 40,000|=5 s; 1; 44,100, 1|E|Voice|A man says one letter or digit|The usual recording|Proven|Original series, N* BRILL, Twitter||clip/brill/0
brill-b|BRILL B|1|{O}brill-b|S|Silence|Nothing|Every sample is 0|Proven||||
quot|QUOT|1|{O}quot|E|Text|A very low flutter|The text "Estab Discon", about 300 times|Proven||{A}sound-pages/quot.mp3|one-offs/quot
"""
T["Second channel"] = f"""
brill-49999|BRILL 49999, the long video|1|{O}brill-49999-long|P|Voice; Computer file|Noise like data being sent. A man says 0 4 9 9 9 three times|The usual recording, under computer files. First the Unreal Engine file of ♐150399 in season 15, then very likely another; beside them `jfxwebkit.dll` of Oracle's JavaFX|Proven (first file, JavaFX, the 4), very likely (0 9 9 9, second file), unknown (the rest)|Season 15 (♐150399): the first file. HULL: very likely the same|{V}13-BRILL49999-1m41-right-filtered.mp3|one-offs/brill-49999-long
relock|RELOCK|1|{O}relock|P|Computer file|A rough noise with silences inserted 61 times a second and in breaks that grow longer|A computer file, not identified|Very likely||{P}clip-relock.mp3|one-offs/relock
n-brill|N* BRILL|1|{O}n-brill|E|Voice|Letters and digits, one after another, for almost seven hours|The sounds of the BRILL videos, joined|Proven|BRILL||one-offs/n-brill
redloc|REDLOC|1|{O}redloc|E|Music; Voice|A slow, distorted song, and a man who spells R E D L O C K|DELOCK's recording, 1.52 times slower|Proven|DELOCK, faster; HARVEST, slower|{A}speed-matches/delock-then-redloc-sped-up-1.52.mp3|one-offs/redloc&t=26&s=15&f=0-8000
zufcho|ZUFCHO|1|{O}zufcho|P|Voice; Other speech; Handshake|Right: a man says E, then the clearest copy of the handshake. Left: a different voice, not understood|Right: the usual recording. Left: not known|Proven (right), unknown (left)||{V}07-ZUFCHO-left-cleaned.mp3|one-offs/zufcho
lone|LONE|1|{O}lone|U|Handshake; Unidentified|Heavy distortion between two copies of the handshake|Not known|Unknown||{V}06-LONE-0m08-cleaned.mp3|one-offs/lone&t=0&s=1.2&f=0-4000
wingset|WINGSET|1|{O}wingset|U|Unidentified|A scratchy sputter with a beat of 1.91 seconds|Not known|Unknown||{A}least-known/wingset.mp3|one-offs/wingset
retio|RETIO|1|{O}retio|P|Music|An old song, distorted|"Away Down East in Maine", Miss Patricola with the Virginians, 1922, at its own speed, with a weaker copy at 0.80 of the pitch. Other notes, which fall by almost two octaves from 1:36 on, are unexplained|Proven (the song), unknown (the other notes)||{P}music.mp3|one-offs/retio
limit|LIMIT|1|{O}limit|U|Unidentified|27 separate sounds in an hour of silence|Not known. The first six return 38 minutes later|Unknown||{A}flash-timing/limit-1-19-3-21.mp3|one-offs/limit&t=770&s=500&f=0-8000
sqen|SQEN and RESQEN|2|{O}sqen {O}resqen|U|Unidentified|A distorted buzz|Not known. The two are one sound, treated in two ways|Unknown|Each other|{P}clip-sqen.mp3|one-offs/sqen&t=10.036&s=2&f=0-4000
brine|BRINE|16|{BRINE}|P|DEPTH recording; Computer file|Loud hiss|Program code at 5,000 bytes a second: the library `Qt5WebKit.dll` from the video editor Shotcut, and `libcef.dll` 3.2272.2029, a browser engine. Under the hiss of seven videos is the DEPTH recording|Proven|The ten numbered videos; DEPTH, 574016||brine/0&t=128&s=14&ch=d&f=0-2000&detail=4&contrast=36
numbered-second-channel|Ten numbered videos of July 2016|10|{BRINE}|P|DEPTH recording; Computer file|Loud hiss|BRINE videos, posted again: program code from two Windows libraries|Proven|BRINE||series/numbered-113450
crem|CREM|1|{O}crem|E|Other speech|A distorted voice, 41 seconds|The first 12 lines of [[poem|the poem]], read aloud|Very likely (lines 7 to 12), likely (lines 1 to 6)|FEND, as text|{A}poem/crem/CREM-whole-cleaned.mp3|one-offs/crem
fend|FEND 5, 7, 9, 12 and 14|5|{S}fend-5|E|Text|Faint clicks|A text of 19 lines, [[poem|the poem]]|Proven|FOND and MAX TEND, in part|{P}text.mp3|series/fend-5
fend|FEND 2, 4, 10, 11, 16 and 17|6|{S}fend-2|E|Text|Faint clicks for a minute and a half, then silence|A text: the alphabet and the digits|Proven|FOND and MAX TEND, in part||series/fend-2&t=76&s=14&f=0-1000
fend|FEND 0, 1, 3, 6, 8, 13, 15, 18 and 19|9|{S}fend-0|S|Silence|Nothing. When amplified, a scratch of two seconds|Probably a rounding error left when silence was saved|Likely|||series/fend-0
fond|FOND|8|{S}fond-0|P|Text; Unidentified|Loud noise on the left, faint clicks on the right|Right: the alphabet and [[poem|the poem]], as text. Left: one passage of 4:18, repeated 6.45 times, not identified|Proven (right), unknown (left)|FEND, MAX TEND||series/fond-0
love|LOVE|1|{O}love|P|Music|Very loud, broken noise|Two sounds, each made far too loud and then added. Likely music, saved as a damaged MP3. The song is not known|Proven (two sounds), likely (music), unknown (song)||{A}love-sound/love-cleaned.mp3|one-offs/love
jalvinsach|JALVINSACH|1|{O}jalvinsach|U|Handshake; Unidentified|A low grinding|Two sounds at once, each overloaded and slowed about 51.4 times, now separated. What they are is not known. The handshake is at both ends|Proven (two sounds; handshake), very likely (the slowing), unknown (what they are)||{A}jalvinsach-layers/as-in-the-video-10m00.mp3|one-offs/jalvinsach&t=0&s=26&f=0-400
max-tend|MAX TEND|1|{O}max-tend|E|Voice; Text|A man spells FREEBIRD3. Then clicks too faint to hear|The usual recording, then the same text as in FOND|Proven|FOND, FEND|{A}voice-page/freebird3.mp3|one-offs/max-tend&t=0&s=22&f=0-8000
recover|RECOVER|1|{O}recover|U|Unidentified|Left: a stuck record. Right: two steady tones|Not known. The left is one sound of 1.73 seconds, four times|Unknown||{P}clip-recover.mp3|one-offs/recover
brother|BROTHER|32|{BROTHER}|U|Unidentified|Distorted noise, different on each side|Not known|Unknown||{P}clip-brother.mp3|series/brother-0
harvest|HARVEST|1|{O}harvest|P|Music; Computer file; Voice; Handshake; Unidentified|A loud, distorted mixture, with squeals and low tones|[[harvest-sound|Two recordings]] played many times, one of them with REDLOC's music. The other, of low tones, is not identified. It also runs beneath, 70.56 times too slow, as a sound file read in VOX ADPCM, a format of telephone systems|Proven (REDLOC, voice), very likely (format), unknown (the rest)|REDLOC, slowed 2.05 times; SLIM 1 and 3|{A}harvest-elsewhere/harvest-then-redloc-then-delock-same-passage.mp3|one-offs/harvest&t=618&s=29&f=0-500&detail=4
slim|SLIM|4|{S}slim-0 {S}slim-1|P|Computer file; Unidentified|Distorted noise on the left, a file played as sound on the right|The right side is a list of 16-bit numbers opened as VOX and slowed, likely an overloaded recording. Which one is not known. The left side of SLIM 1 and 3 holds 222 seconds of HARVEST's sound|Very likely (format), proven (HARVEST's sound), unknown (the recording; the rest of the left side)|HARVEST: SLIM 1 and 3, left|{A}slim-page/left-slim-0.mp3|series/slim-0
rapid|RAPID|1|{O}rapid|U|Handshake; Unidentified|52 seconds of what may be distorted speech, between two parts of the handshake. Then silence|Not known. No word has been established|Unknown||{V}08-RAPID-0m28-cleaned.mp3|one-offs/rapid&t=0&s=1&f=0-4000
locus|LOCUS|16|{LOCUS}|P|Computer file|A low rumble, like a rock tumbler, for seven hours|Four Windows files, 180 bytes a second: three of the game *Command & Conquer 3* (LOCUS 2, 14, 6) and `libcef.dll`, shipped with a game on Unreal Engine 4 (the others)|Proven (`libcef.dll`; the game's launcher), very likely (its other two files)|ROOT (from LOCUS 12)|{A}root-locus-sound/LOCUS-12-8-times-as-fast.mp3|series/locus-12&t=14000&s=20&f=0-2000
crimp|CRIMP|1|{O}crimp|P|Text; Unidentified|Left: a sound like a motor, with clicks. Right: a pulse every 60 milliseconds|Left: not known. Right: the word LIST, in the height of the pulses|Unknown (left), proven (right)|||one-offs/crimp
clean|CLEAN|8|{S}clean-0 {S}clean-1 {S}clean-2|E|Text|Left: one short sound, slower each time. Right: a low flutter|Right: a text of the words "GREET", "stabilitory", "hold", "testing" and "no_results". Left: a list of the characters of MS-DOS|Proven||{A}speed-matches/clean-3rd-then-4th-sped-up-4.mp3|series/clean-0&t=0&s=100&f=0-4000
fold|FOLD|1|{O}fold|U|Handshake; Unidentified|Electrical buzz, pulses, and parts of the handshake|Not known|Unknown||{P}clip-fold.mp3|one-offs/fold&t=0&s=1&f=0-4000
breadth|BREADTH|2|{S}breadth-0|S|Silence|Nothing|Every sample is 0|Proven||||
stem|STEM|1|{O}stem|S|Silence|Nothing|Every sample is 0|Proven||||
upright|UPRIGHT|1|{O}upright|U|Unidentified|A whistling tone, like a bad flute or a disk drive|Not known|Unknown||{A}least-known/upright.mp3|one-offs/upright
diagonal|DIAGONAL|1|{O}diagonal|U|Unidentified|Loud noise for 3 minutes 30 seconds, then silence|Not known. It changes in step with 802.109 ticks a second|Unknown||{P}clip-diagonal.mp3|one-offs/diagonal&t=195&s=20&f=0-8000
moth|MOTH|55, one without sound|{S}moth-0 {S}moth-5 {S}moth-47 {S}moth-55|U|Handshake; Unidentified|A steady hum of 15 seconds, a long silence, then 11 minutes of noise with sliding lines|Not known. It opens with the handshake, slowed to 92%. The sliding lines are very likely those of a phaser, a sound effect, and the sound before it was very likely plain noise|Unknown||{P}clip-moth.mp3|series/moth-0&t=0&s=15.5&ch=l&f=0-4000&detail=4
golden|GOLDEN|1|{O}golden|P|Computer file|Low noise, loud and quiet in turn, with a high whine|A Windows event log, raised in pitch. Whose log it is, is unknown|Proven||{P}clip-golden.mp3|one-offs/golden
dual|DUAL|10|{S}dual-0 {S}dual-9|E|Handshake; Text|A whirring machine, in bursts, with half of the handshake at both ends|The quiet parts spell "THERE IS ALWAYS MORE", one letter for about two seconds. The machine noise is the same sentence, played fast in a loop of 1.19 seconds|Proven||{P}clip-dual.mp3|series/dual-0&t=0&s=1.2&f=0-4000
hull|HULL|1|{O}hull|P|Computer file|Grinding, like data being sent|A Blueprint of the Unreal Engine 4, very likely the left paddle of a game of Pong|Proven (a Blueprint), very likely (the paddle; the same file in other videos)|Season 15 (♐150399) and BRILL 49999: very likely the same file|{P}clip-hull.mp3|one-offs/hull
broad|BROAD|10|{S}broad-0|P|Computer file|A thrum that grows stronger after 16 minutes|Four libraries of Microsoft Silverlight, an add-on for web browsers, in 64.8% of the sound, under a noise of unknown source. The rest is very likely files too|Proven for 64.8%||{V}03-BROAD-7m29-original.mp3|series/broad-0&t=1960&s=30&f=0-4000
lanyard|LANYARD|1|{O}lanyard|U|Unidentified|A grinding warble with a slow bass pulse|Not known|Unknown||{A}least-known/lanyard.mp3|one-offs/lanyard
bring|BRING|1|{O}bring|U|Unidentified|Long clear tones, then a dense crackle, then tones again|Not known|Unknown||{A}least-known/bring.mp3|one-offs/bring
holdout|HOLDOUT|1|{O}holdout|E|Text; Computer file|Like a pager or a dial-up modem, for an hour and a half|[[poem|The poem]], spelled with one noise a second for each character. The noises were very likely cut from the search index of an Unreal Engine Blueprint|Proven (text), very likely (file)|RESET STRANGE YD|{A}holdout-page/first-30-seconds.mp3|one-offs/holdout&t=1000&s=10&f=0-8000
reset-strange-yd|RESET STRANGE YD|1|{O}reset-strange-yd|E|Text; Computer file|Like a pager or a dial-up modem|HOLDOUT's recording, posted again: the poem, one noise for each character|Proven (text), very likely (file)|HOLDOUT||one-offs/reset-strange-yd&t=1000.07&s=10&f=0-8000
"""
T["Stabilitory Newing"] = f"""
sn-brother|⊕BROTHER|56|{SNB}|P|Computer file; Replayed samples|Chirps and buzzes|Short recordings replayed at different speeds. In ⊕BROTHER 16 many are pieces of computer files, as in ⊕RATE. ⊕BROTHER 13 and 32 play some of the same pieces. The other eight are undecided, except one sample in ⊕BROTHER 4 and 5, very likely a list of numbers|Very likely (⊕BROTHER 13, 16 and 32), unknown (the rest)|⊕BELT and ⊕RATE: samples in ⊕BROTHER 13 and 32; ⊕RATE: the notes and samples of ⊕BROTHER 16|{A}sn-samples/brother32-slowed-5-semitones-then-brother32.mp3|brother/0
rate|⊕RATE|1|{O}rate|P|Computer file; Replayed samples|Chirps and buzzes|To 3:24 the notes of ⊕BROTHER 16, played again with samples 1.132 times slower. Many samples are pieces of computer files. Some are a search index of the Unreal Engine|Proven (the notes to 1:28; the index), very likely (other files)|⊕BROTHER 16, the same notes and samples; ⊕BELT 12, one short sound|{A}speed-matches/rate-then-brother16-slowed-1.132.mp3|one-offs/rate
belt|⊕BELT|25|{BELT}|P|Computer file; Replayed samples|Robotic chirps, in places like a video game|Short recordings replayed at different speeds. Many are pieces of computer files. Those recognized are from the Unreal Engine: a search index and a list of contents|Proven (search index), very likely (list of contents), unknown (the rest)|⊕BROTHER 13 and 32: samples|{P}samples.mp3|belt/2
"""
T["OT channel"] = f"""
loyal|LOYAL|1|{O}loyal|E|Music|Crackling. Sped up, it is violin music|The theme of *Fairy Tail* by Yasuharu Takanashi, played by Taylor Davis and Lara de Wit, slowed|Proven (8:44 to 14:47, the sixth that could be compared), likely (the rest)|||one-offs/loyal
cullet|CULLET|1|{O}cullet|E|Text|A low flutter, for nearly five hours|A text: the color of every frame of the video, as numbers|Proven|||one-offs/cullet&t=17300&s=60&f=0-4000
"""
T["First Twitter account"] = f"""
el|EL|4,891|=3 s; 1; 44,100, 1|E|Voice|A man says one letter or digit|The usual recording. A random number generator selected each character|Proven|RIA, LEE, April 10, NIL||clip/el/0
ria|RIA|625|=3 s; 1; 44,100, 1|E|Voice|A man says one letter or digit|The usual recording. A random number generator selected each character|Proven|EL, LEE, April 10, NIL||clip/ria/0
lee|LEE|16,384 numbers|=3 s; 1; 44,100, 1|E|Voice|A man says one letter or digit|The usual recording. A random number generator selected each character|Proven|EL, RIA, April 10, NIL||clip/lee/217
april-10|The April 10 series|932|=3 s; 1; 44,100, 1|E|Voice|A man says one letter or digit|The usual recording|Proven|EL, RIA, LEE, NIL||clip/april-10/1219
nil|NIL|30,663|=3 s; 1; 44,100, 1|E|Voice|A man says one letter or digit|The usual recording. A random number generator selected each character|Proven|EL, RIA, LEE, April 10||clip/nil/0
point|POINT|5,804|=4 s; 1; 44,100, 1|E|Voice|A man says one letter or digit|The usual recording. A random number generator selected each character|Proven|The same reading, in other files||clip/point/2562
cab|CAB|1,024 numbers|=3 to 6 s; 19; 44,100, 2|P|Static; Handshake|Bursts of static|[[sequence|Letters that spell "sequence" twice, with two extra s's]], as computer code: loud is 1, quiet is 0. In 44 of 1,009 clips, the handshake. A random number generator selected each sound|Proven (letters), unknown (handshake)|MUL|{P}static.mp3|clip/cab/267&t=2.4&s=1.2&f=0-4000
mul|MUL|4,096 numbers|=3 to 6 s; 19; 44,100, 2|P|Static; Handshake|Bursts of static|The same as CAB. In 222 of 3,979 clips, the handshake|Proven (letters), unknown (handshake)|CAB||clip/mul/32&t=2.4&s=1.2&f=0-4000
574016|574016|1|{O}574016|U|DEPTH recording; Handshake|Low, voice-like sounds over a hum|Not known. The beginning of the DEPTH recording|Proven (the shared recording), unknown (what it is)|DEPTH, BRINE|{P}recording.mp3|one-offs/574016&t=0&s=1&f=0-4000
depth|DEPTH|30,001 numbers|=2 s; 100; 44,100, 2|U|DEPTH recording; Handshake|Low, voice-like sounds, cut into 100 pieces|Not known. The order of all pieces is known. It may be a voice, and shows no sign of being a file|Proven (the shared recording), unknown (what it is)|574016, BRINE|{A}depth/DEPTH-100-sounds.mp3|
"""
T["Second Twitter account (disputed)"] = f"""
fmi|FMI|16|=18 s; 0; none|S|Silence|Nothing. The files have no sound track|The community described nearly all as silent|Reported||||
ddr-done|DDR DONE|1|{O}ddr-done|U|Handshake; Unidentified|The handshake, silence, then static that rises in pitch|Not known. The end is the handshake again, bent|Unknown||{A}handshake-page/ddr-end.mp3|one-offs/ddr-done&t=0&s=1.4&f=0-4000
second|SECOND|5,812, of which 5 are held|=1:12; not counted; 44,100 or 48,000, 2 (re-uploads)|U|Unidentified|Loud, harsh noise, in places like an alarm|Not known. Two of the five soundtracks held consist of short tones on the beat of 124 a minute. The community reported a small number of soundtracks, used again and again|Unknown||{V}11-SECOND2106-0m05-half-speed.mp3|
strand|STRAND|198, of which 2 are held|=1:00; not counted; 44,100 or 48,000, 2 (re-uploads)|U|Unidentified|Not described|Not known. STRAND 0 and 1 play pieces of one longer sound|Unknown||||
revi|REVI|1|{O}revi|U|Unidentified|Overloaded tones|One stereo recording, added into one channel. The recording is not known|Unknown||{A}revi-layers/one-channel-file-0m18.mp3|one-offs/revi
"""
T["Third channel (disputed)"] = f"""
port|PORT|1|{O}port|U|Unidentified|A sputter, almost musical, with 29 bursts of a high tone|Not known|Unknown||{P}clip-port.mp3|one-offs/port&t=150&s=70&f=0-16000
run|RUN|1|{O}run|U|Handshake; Unidentified|The handshake, then loud repeating noise over an organ-like chord. Then silence|Not known. The handshake was copied from ZUFCHO|Very likely (copied), unknown (noise)|ZUFCHO: the handshake|{P}clip-run.mp3|one-offs/run&t=0&s=160&f=0-8000
node|NODE|1|{O}node|U|Unidentified|Five short sounds: one squeal twice, crunching, a high noise and a melody|Not known. A listener recognized a car in the video of "Windowlicker"; not checked|Unknown||{A}node-page/melody.mp3|one-offs/node&t=8218&s=14&f=0-4000
sern|SERN|1|=1:01:12; not counted; none|N|Not held|A warbling noise. A man says G U O E N 3 S|Reported to be the usual recording|Reported||||
zoro|ZORO|1|=not known; not counted; none|N|Not held|Not known|Not known|Unknown||||
coef|COEF|1|{O}coef|U|Unidentified|A constant, very loud stream with a high whine|Not known|Unknown||{P}clip-coef.mp3|one-offs/coef
neo|NEO|1|{O}neo|U|Unidentified|A quick sputter for 7:30, then silence|Not known. Something that lasted 30 seconds, slowed 14.9 times|Very likely (slowed), unknown (what it is)||{A}unstretched/neo-restored-whole.mp3|one-offs/neo&t=440&s=12&f=0-4000
azo|AZO|5|{fam(O + 'azo-', range(5))}|S|Silence|Nothing|Every sample is 0|Proven||||
diff|DIFF|1|{O}diff|U|Unidentified|Interference with a repeating beat|Not known|Unknown||{P}clip-diff.mp3|one-offs/diff
cfo|CFO|1|{O}cfo|S|Silence|Nothing|Every sample is 0|Proven||||
gen|GEN|1|{O}gen|U|Unidentified|A low warble with noise like data|Not known|Unknown||{P}clip-gen.mp3|one-offs/gen&t=2180&s=30&f=0-4000
root|ROOT|1|{O}root|P|Computer file|A low rumble|The sound of LOCUS 12, taken from YouTube's copy: part of `libcef.dll`, a browser engine|Proven|LOCUS 7 and 12|{A}root-locus-sound/ROOT-8-times-as-fast.mp3|one-offs/root&t=14000.04&s=20&f=0-2000
form|FORM|3|{fam(O + 'form-', range(3))}|P|Computer file|Dense tones and noise|One file, slowed 4.23 times and cut in three. It holds four animations, probably from a game. The file is not known|Proven (a file), likely (from a game)||{A}unstretched/form2-restored-from-7m30-the-pictures.mp3|one-offs/form-0&t=600&s=10&f=0-8000&detail=4
"""
# passages that a soundtrack plays more than once: the table of clear loops in test-log-soundtracks.md (analysis/loops/), and for the last four lines the pages of the videos
LOOPS = {"FOND": "Left: 4:18, 6.45 times", "PORT": "11:55, six times, two of them cut short", "HOLDOUT": "11:45, about 3.3 times, and later again", "RESET STRANGE YD": "As HOLDOUT",
  "JALVINSACH": "About an hour, started three times, changed", "GOLDEN": "Passages of 55 and 41 minutes. Over 80% is heard more than once", "LOCUS": "LOCUS 2 only: 11:00, in three runs, and 3:08, about 16 times",
  "SLIM": "Left, SLIM 0 and 2: 1.9 s, about 379 times. SLIM 1 and 3: 3.8 s, less certain", "⊕RATE": "Left: 17.6 s, about 10 times", "⊕BELT": "⊕BELT 14 and 15: 4.5 s. Others have further repeats",
  "DUAL": "One loop of 1.19 s throughout. 63% returns in longer pieces", "CLEAN": "Left: one short sound, 43 times at each speed", "HARVEST": "One recording of 549 s and two parts of another, 175 s each, many times",
  "LOVE": "The opening passage, three times", "RECOVER": "Left: 1.73 s, four times", "LIMIT": "Six sounds, twice, with a different wave"}
CLASS = dict(E="Explained", P="Partly explained", U="Unexplained", S="Silent", N="Not held")

def dur(s):   # cut off to whole seconds, as the player shows a length
    s = int(float(s)); return f"{s // 3600}:{s % 3600 // 60:02}:{s % 60:02}" if s >= 3600 else f"{s // 60}:{s % 60:02}"
def span(L, f): L = sorted(set(L)); a, b = f(L[0]), f(L[-1]); return a if a == b else f"{a.removesuffix(' Hz')} to {b}"
def hz(v): v = int(v); return (f"{v:,}" if v < 100 else f"{round(v, -1):,}" if v < 1000 else f"{round(v, -2):,}") + " Hz"
def text(s):
    s = e(s)
    def link(m):
        page = m[1]
        assert any(os.path.exists(f"{d}/{page}.md") for d, _, _ in os.walk(ROOT + "wiki/pages")), page
        return f'<a href="/wiki/{page}">{m[2]}</a>'
    s = re.sub(r"\[\[([\w-]+)\|([^\]]+)\]\]", link, s)
    return re.sub(r"\*([A-Z][^*]+)\*", r"<i>\1</i>", re.sub(r"`([^`]+)`", r"<code>\1</code>", s))
# files that hold one recording: the pairs of same.txt, and MOTH (moth.txt). MAX TEND shares one page of text with FEND 2 and is not the same soundtrack.
same = {}
def root(k):
    while same.get(k, k) != k: k = same[k]
    return k
for l in open(H + "same.txt", encoding="utf-8").read().split("THE SAME RECORDING")[1].split("NOT SHOWN")[0].split("\n"):
    m = re.match(r"[\d.]+  (\S+) ~ (\S+)  ", l)
    if m and "one-offs/max-tend" not in m.groups(): same[root(m[2])] = root(m[1])
for i in (5, 47, 55): same[root(f"{S}moth-{i}")] = root(f"{S}moth-0")

COLS = [("name", "Video"), ("play", "Listen"), ("heard", "What is heard"), ("is", "What it is"), ("class", "Class"), ("sure", "Certainty"), ("length", "Length"), ("loop", "Repeats"), ("sound", "With sound"), ("same", "Same sound in"),
        ("kind", "Kind"), ("channel", "Channel"), ("n", "Videos"), ("files", "Sound files"), ("rate", "Samples a second, channels"), ("hz", "99% below")]
MORE = {"kind", "channel", "n", "files", "rate", "hz"}
out = ['<div class="catalogue" id="catalogue"><table><thead><tr>' + "".join(f'<th scope="col" data-k="{k}"{" data-more" if k in MORE else ""}>{h}</th>' for k, h in COLS) + "</tr></thead><tbody>"]
n = collections.Counter(); files = collections.Counter(); recs = collections.Counter(); bykind = collections.defaultdict(set); hours = collections.Counter(); names = collections.defaultdict(list); kinds = collections.Counter(); used, seen = set(), set(); clips = []
for channel, body in T.items():
    for l in body.strip().split("\n"):
        f = [x.strip() for x in re.sub(r"\[\[([\w-]+)\|", "[[\\1\0", l).split("|")]; f = [x.replace("\0", "|") for x in f]
        page, name, videos, keys, cl, kind, heard, what, sure, shared, play, at = f[:12]
        n[cl] += 1; names[cl].append(name)
        for k in kind.split("; "): kinds[k] += 1
        if keys[0] != "=":
            K = keys.split(); R = [M[k] for k in K]; again = K and all(root(k) in seen for k in K)
            files[cl] += len([k for k in K if k not in used]); new = {root(k) for k in K} - seen; recs[cl] += len(new); seen |= new; used |= set(K); [bykind[k].update(root(q) for q in K) for k in kind.split('; ')]
            length = span([float(v[4]) for v in R], dur); by = max(float(v[4]) for v in R); L = [v for v in R if float(v[5]) > 0]
            some = "None" if not L else "All" if all(float(v[5]) > .97 * float(v[4]) for v in R) else span([float(v[5]) for v in R], dur); sby = max(float(v[5]) for v in R)
            loud = [max(int(v[17]), int(v[18])) for v in L if v[17]]; top = span(loud, hz) if loud else ""; tby = max(loud, default="")
            rate = " or ".join(sorted({f"{int(v[2]):,}, {v[3]}" for v in R})); count = 10 if name.startswith("Ten numbered") else len(K)   # ten of BRINE's files
        else:
            length, count, rate = keys[1:].split("; "); m = re.match(r"(?:(\d+):)?(\d+):(\d+)|(\d+)", length); by = "" if not m else int(m[4]) if m[4] else int(m[1] or 0) * 3600 + int(m[2]) * 60 + int(m[3]); some = {"S": "None"}.get(cl, ""); sby = 0 if cl == "S" else ""; top = tby = ""
            clips.append((cl, name, count))
        listen = ""
        if play: assert os.path.exists(ROOT + play), play; listen += f'<button type="button" data-src="{e(play)}" aria-label="Play a clip of {e(name)}">Play</button> '
        if at: listen += f'<a href="/wiki/sound-viewer#{e(at)}" aria-label="{e(name)} in the sound viewer">Viewer</a>'
        cell = dict(heard=text(heard), sure=text(sure), play=listen, length=length, sound=some, loop=text(LOOPS.pop(name, "")), same=text(shared), kind=e(kind), channel=e(channel), n=videos, files=str(count), rate=rate, hz=top)
        cell["is"] = text(what); cell["class"] = f'<span class="k{cl}">{CLASS[cl]}</span>'
        num = dict(length=by, sound=sby, hz=tby, n=re.sub(r"\D", "", videos.split(" ")[1 if videos.startswith("about") else 0]), files=count if str(count).isdigit() else "")
        row = f'<tr><th scope="row"><a href="/wiki/{page}">{text(name)}</a></th>'
        for k, h in COLS[1:]: row += f'<td data-k="{k}" data-h="{h}"' + (" data-more" if k in MORE else "") + (f' data-v="{num[k]}"' if k in num else "") + f">{cell[k]}</td>"
        out.append(row + "</tr>")
out.append("</tbody></table></div>")
assert not LOOPS, LOOPS
open(H + "table.html", "w", encoding="utf-8").write("\n".join(out) + "\n")
C = [f"rows: {sum(n.values())}", "", "class | rows | sound files of long videos | different recordings among them"]
for c in CLASS: C.append(f"{CLASS[c]} | {n[c]} | {files[c]} | {recs[c]}")
withsound = sum(recs[c] for c in "EPU")
C += [f"together | {sum(n.values())} | {sum(files.values())} | {sum(recs.values())}", f"with sound | {sum(n[c] for c in 'EPU')} | {sum(files[c] for c in 'EPU')} | {withsound}", "",
      "A recording that stands in two rows is counted in the first of them. SQEN and RESQEN, DELOCK and REDLOC are counted as two each.", "", "rows that are series of short clips, or not held: class | name | different sounds"]
C += [f"{CLASS[a]} | {b} | {c}" for a, b, c in clips]
C += ["", "kinds, by rows (a row can have several):"] + [f"{k}: {v}" + (f", with {len(bykind[k])} different recordings in long videos" if bykind[k] else "") for k, v in kinds.most_common()]
C += [""] + [f"{CLASS[c]}: {'; '.join(names[c])}" for c in CLASS] + ["", "in measures.tsv and in no row: " + ", ".join(sorted(set(M) - used))]
HEAD = "first video with this sound|codec|samples a second|channels|length, s|seconds with sound|last second with sound|last value not 0, s|mean, left|mean, right|lowest, left|highest, left|lowest, right|highest, right|share below 0, left|share below 0, right|likeness of the channels|99% below, Hz, left|99% below, Hz, right|99.9% below, Hz, left|99.9% below, Hz, right".split("|")
assert max(map(len, M.values())) == len(HEAD); open(H + "measures-headed.tsv", "w", encoding="utf-8").write("\n".join("\t".join(v) for v in [HEAD] + list(M.values())) + "\n")
open(H + "counts.txt", "w", encoding="utf-8").write("\n".join(C) + "\n"); print("\n".join(C))
