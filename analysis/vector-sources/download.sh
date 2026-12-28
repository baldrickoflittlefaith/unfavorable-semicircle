# V=WORK bash download.sh      WORK: an empty folder
cd $V; : > dl.log
D() { n=$1; u=$2; mkdir -p dl/$n; f=dl/$n/$(basename "${u%%\?*}"); [ -s "$f" ] && return
 used=$(du -sb dl | cut -f1); [ $used -gt 5900000000 ] && { echo "BUDGET $n skipped"; return; }
 curl -sL --fail -m 3000 --limit-rate 60M -A generic-client "$u" -o "$f"; echo "$n|$u|$?|$(stat -c %s "$f" 2>/dev/null)|$(sha256sum "$f" 2>/dev/null | cut -d' ' -f1)" >> dl.log; }
G=https://github.com
D ocal018 http://deb.debian.org/debian/pool/main/o/openclipart/openclipart_0.18+dfsg.orig.tar.gz
D tango http://tango.freedesktop.org/releases/tango-icon-theme-0.8.90.tar.gz
D gnome https://download.gnome.org/sources/gnome-icon-theme/3.12/gnome-icon-theme-3.12.0.tar.xz
D gnomex https://download.gnome.org/sources/gnome-icon-theme-extras/3.12/gnome-icon-theme-extras-3.12.0.tar.xz
D adwaita https://download.gnome.org/sources/adwaita-icon-theme/3.22/adwaita-icon-theme-3.22.0.tar.xz
D breeze https://download.kde.org/Attic/frameworks/5.31/breeze-icons-5.31.0.tar.xz
D oxygen https://download.kde.org/Attic/4.14.3/src/oxygen-icons-4.14.3.tar.xz
D fa $G/FortAwesome/Font-Awesome/archive/refs/tags/v4.7.0.tar.gz
D flags $G/lipis/flag-icon-css/archive/refs/tags/2.8.0.tar.gz
S=$(curl -s -m 30 -A generic-client "https://api.github.com/repos/game-icons/icons/commits?until=2017-03-01T00:00:00Z&per_page=1" | python3 -I -c "import json,sys;print(json.load(sys.stdin)[0]['sha'])"); echo "game-icons commit $S" >> dl.log
D gameicons $G/game-icons/icons/archive/$S.tar.gz
H=https://huggingface.co/datasets/nyuuzyou/openclipart/resolve/main/openclipart_
for i in 14 06 12 17; do D ocal$i $H$i.jsonl.zst; done
D twemoji $G/twitter/twemoji/archive/refs/tags/v2.2.3.tar.gz
D emojione $G/joypixels/emojione/archive/refs/tags/v2.2.7.tar.gz
D noto $G/googlefonts/noto-emoji/archive/refs/tags/v2017-05-18-cook-color-fix.tar.gz
D ocal02 ${H}02.jsonl.zst
D oil https://downloads.sourceforge.net/project/openiconlibrary/0.11/open_icon_library-standard-0.11.tar.bz2
echo DONE >> dl.log
