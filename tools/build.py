"""Render the scripted GIFs into ../gifs (32x32) and ../preview (128x128).

    python3 tools/build.py            # all of them
    python3 tools/build.py captcha    # just one
"""
import sys
from multiprocessing import Pool
from pathlib import Path
import engine, jokes_a, jokes_b  # noqa: F401  (importing registers the scenes)

ROOT = Path(__file__).resolve().parent.parent

def build(name):
    F, D = engine.render(name)
    engine.save(ROOT / 'gifs' / f'claude-rover-{name}.gif', F, D)
    engine.save(ROOT / 'preview' / f'claude-rover-{name}.gif', F, D, scale=4)

if __name__ == '__main__':
    with Pool() as p:
        p.map(build, sys.argv[1:] or list(engine.GIFS))
