#!/usr/bin/env python3
"""Custom animated motion graphics: an HTML page drawn frame by frame over the video.

edit.json:  "mograph": {"file": "mograph.html"}      (next to edit.json)

The page is 1080x1920, transparent, and defines `window.draw(t)` which draws the exact picture for
time t (seconds). No CSS animations or timers: everything must depend only on t. The repo fonts are
available by their font names, and window.ASSET(name) gives the URL of a file in Raw/<project>/.

    python tools/mograph.py "<edit.json>" --at 1.0,4.5      # still check (transparent PNGs)
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
from pathlib import Path

from common import EDITS, FONTS, REPO, die, resolve

HERE = Path(__file__).resolve().parent


def frames(edit: dict, out: Path, times: list, scale: float) -> None:
    """Draw the given times to out/00000.png ... using a few Chromium pages side by side."""
    import html_captions
    import urdu_text
    fonts = html_captions.fonts()
    fonts += [{"family": fam, "path": str(p), "weight": w, "style": "normal"} for fam, stem, w in urdu_text.FONT_FILES
              if (p := next(FONTS.rglob(stem + ".ttf"), None))]
    src = edit["_dir"] / edit["mograph"]["file"]
    if not src.exists():
        die(f"mograph file not found: {src}")
    out.mkdir(parents=True, exist_ok=True)
    job = {"page": str(src), "raw": str(EDITS / "Raw" / edit["project"]), "scale": scale, "times": times,
           "out": str(out), "fonts": fonts, "workers": max(1, min(4, os.cpu_count() or 2))}
    (out / "job.json").write_text(json.dumps(job), encoding="utf-8")
    r = subprocess.run(["node", str(HERE / "htmlcaps" / "mograph.js"), str(out / "job.json")], capture_output=True, text=True)
    if r.returncode:
        die(f"mograph failed: {(r.stderr or r.stdout)[-900:]}")


def build(edit: dict, work: Path, fps: int, total: float) -> Path:
    """All frames for the video (re-used while the page and the size stay the same). Returns the pattern."""
    src = edit["_dir"] / edit["mograph"]["file"]
    scale = edit["output"]["width"] / 1080
    n = int(round(total * fps)) + 1
    key = hashlib.md5(src.read_bytes() + f"{scale}|{fps}|{n}".encode()).hexdigest()
    out = edit["_dir"] / "work" / f"mograph-{edit['output']['width']}"
    done = out / "done.txt"
    if not (done.exists() and done.read_text() == key):
        shutil.rmtree(out, ignore_errors=True)
        frames(edit, out, [round(i / fps, 4) for i in range(n)], scale)
        done.write_text(key)
    return out / "%05d.png"


def main() -> None:
    import edl
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("edit")
    ap.add_argument("--at", required=True)
    a = ap.parse_args()
    edit = edl.load(resolve(a.edit))
    out = edit["_dir"] / "work" / "mograph-check"
    shutil.rmtree(out, ignore_errors=True)
    frames(edit, out, [float(x) for x in a.at.split(",")], 1)
    print(out.relative_to(REPO))


if __name__ == "__main__":
    main()
