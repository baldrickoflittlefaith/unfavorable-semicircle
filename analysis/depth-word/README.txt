574016-whole-cleaned.mp3: from the project folder, with a Python that has torch and soundfile:
  python analysis/voice-hunt/cut.py analysis/voice-hunt analysis/voice-hunt/inputs/items.tsv analysis/depth-word/full-clip.tsv OUTDIR
  then ffmpeg -i OUTDIR/*.wav -b:a 96k 574016-whole-cleaned.mp3
  Left channel, one pass of noise reduction, 0 to 21.2 s. The older clip in voice-hunt/clips starts at 2 s.
574016-whole-cleaned-slower.mp3: the same at three-quarter speed and unchanged pitch (ffmpeg -af atempo=0.75)
