#!/bin/sh
# Prepares this copy of the repository for work, on Linux, macOS and Windows with WSL.
#   ./setup.sh          checks the programs needed and installs the Python packages into .venv
#   ./setup.sh --help   shows the other choices: website, videos, Reddit threads, fonts, checks
# It never uses sudo and changes nothing outside this folder. The work is done by tools/setup.py;
# this part only finds a Python that is new enough.
cd "$(dirname "$0")" || exit 1
older=
for python in ${PYTHON:-python3.14 python3.13 python3.12 python3 python}; do
    command -v "$python" >/dev/null 2>&1 || continue
    if "$python" -c 'import sys; sys.exit(sys.version_info < (3, 12))' 2>/dev/null; then
        exec "$python" -B tools/setup.py "$@"
    fi
    version=$("$python" -c 'import sys; print("%d.%d" % sys.version_info[:2])' 2>/dev/null) && older="${older:-$version}"
done
if [ -n "$older" ]; then echo "Python 3.12 or later is needed. This computer has Python $older." >&2
else echo "Python 3.12 or later is needed. None was found." >&2; fi
cat >&2 <<'END'
One of these commands installs it:

    sudo apt install python3 python3-venv     Debian 13, Ubuntu 24.04 or later
    sudo dnf install python3                  Fedora
    sudo pacman -S python                     Arch Linux
    brew install python                       macOS, with Homebrew (https://brew.sh)

Older systems can use https://www.python.org/downloads/. An older Python may stay installed beside
the new one. If the new one is not found, name it: PYTHON=/path/to/python3 ./setup.sh
END
exit 1
