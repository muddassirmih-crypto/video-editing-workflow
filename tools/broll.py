#!/usr/bin/env python3
"""Owner's saved B-roll library (assets/broll/library.json).

    python3 tools/broll.py list                       # all clips
    python3 tools/broll.py get milk --project my-reel # every clip tagged 'milk' (or an id, or 'all')

Clips are downloaded into "Video Edits/Raw/<project>/broll/<id>.mp4".
"""
import argparse, json, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIB = ROOT / "assets" / "broll" / "library.json"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    g = sub.add_parser("get")
    g.add_argument("what", help="clip id, tag, or 'all'")
    g.add_argument("--project", required=True)
    a = ap.parse_args()
    clips = json.loads(LIB.read_text())["clips"]
    if a.cmd == "list":
        for c in clips:
            print(f"{c['id']:16} {c['duration']:5.1f}s  [{', '.join(c['tags'])}]\n    {c['desc']}"
                  + (f"\n    ! {c['watch_out']}" if c["watch_out"] else ""))
        return
    pick = [c for c in clips if a.what in ("all", c["id"]) or a.what in c["tags"]]
    if not pick:
        sys.exit(f"No clip matches '{a.what}'. Try: tools/broll.py list")
    out = ROOT / "Video Edits" / "Raw" / a.project / "broll"
    out.mkdir(parents=True, exist_ok=True)
    for c in pick:
        dst = out / f"{c['id']}.mp4"
        if dst.exists():
            print(f"= {dst} (already there)")
            continue
        local = ROOT / c.get("file", "")
        if c.get("file") and local.exists():
            shutil.copy(local, dst)
        else:
            subprocess.run(["yt-dlp", "-q", "--no-warnings", "-f", "bv*+ba/b", "--merge-output-format", "mp4",
                            "-o", str(dst), c["url"]], check=True)
        print(f"+ {dst}  (use {c['use'][0]}-{c['use'][1]} s)" + (f"  ! {c['watch_out']}" if c["watch_out"] else ""))


if __name__ == "__main__":
    main()
