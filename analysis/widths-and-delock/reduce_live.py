"""One colour per frame for the live AZO 0, with the project's own reduce() from viewer/composites.py.
Usage (project folder): python3 analysis/widths-and-delock/reduce_live.py"""
import sys; sys.path.insert(0, "viewer")
from pathlib import Path
from composites import reduce
reduce((Path("sources/web-finds/third-channel-live/AZO 0 - gZ5qUx1h9m8.mp4").resolve(), Path("analysis/widths-and-delock/data/azo-0-live.rgb").resolve()))
