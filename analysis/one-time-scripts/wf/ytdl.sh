cd /path/to/work
for v in nTceMc5r1Jw rBz9bUTsRMM _rWvYAIGyHo Zi-uLgHqHm0 UY7M225eQ8A 9tj_mZ8aAaE FC3TFXtwRKo r9Fsa2TjMXA ti-dVW442Q4 vOra5i8zTsE AxUNUKdJ1eI U4GtoIUQeYo eMac1rb_sY4 dlF3CK1TgOM uyC9p_vEv1E LktOEvuf53c; do
.venv/bin/python3 gate.py run --media youtube -- yt-dlp --no-progress -f 'bv*+ba/b' --write-info-json --write-thumbnail -P /path/to/unfavorable-semicircle/sources/web-finds/youtube-reuploads -o '%(id)s.%(ext)s' -- $v; done
