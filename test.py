#!/usr/bin/env python3
"""Local checks for the Astral Age Sprint entry.

Verifies video.mp4 (H.264 + audio, vertical 1080x1920, 30-90 s, <=100 MiB),
keyframes.jpg (1004x886, <1 MiB), main.py (stdlib-only, copies the sheet to
/output/entry.png), and the repo layout. Prints one PASS/FAIL line per check.
Usage: python3 test.py
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PASS = 0
FAIL = 0


def check(name, ok, detail=""):
    global PASS, FAIL
    if ok:
        PASS += 1
        print(f"PASS {name} {detail}".rstrip())
    else:
        FAIL += 1
        print(f"FAIL {name} {detail}".rstrip())


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries",
         "stream=codec_type,codec_name,width,height",
         "-show_entries", "format=duration,size",
         "-of", "json", path],
        capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def main():
    video = os.path.join(HERE, "video.mp4")
    sheet = os.path.join(HERE, "keyframes.jpg")
    main_py = os.path.join(HERE, "main.py")

    check("video.mp4 exists", os.path.isfile(video))
    if os.path.isfile(video):
        size = os.path.getsize(video)
        check("video.mp4 <= 100 MiB", size <= 100 * 1024 * 1024, f"({size} bytes)")
        info = probe(video)
        vstreams = [s for s in info["streams"] if s["codec_type"] == "video"]
        astreams = [s for s in info["streams"] if s["codec_type"] == "audio"]
        check("video stream is H.264",
              bool(vstreams) and vstreams[0]["codec_name"] == "h264")
        if vstreams:
            check("video is vertical 1080x1920",
                  vstreams[0]["width"] == 1080 and vstreams[0]["height"] == 1920,
                  f"({vstreams[0]['width']}x{vstreams[0]['height']})")
        dur = float(info["format"]["duration"])
        check("duration 30-90 s", 30 <= dur <= 90, f"({dur:.2f} s)")
        check("has an audio track", bool(astreams),
              f"({astreams[0]['codec_name'] if astreams else 'none'})")

    check("keyframes.jpg exists", os.path.isfile(sheet))
    if os.path.isfile(sheet):
        size = os.path.getsize(sheet)
        check("keyframes.jpg < 1 MiB", size < 1024 * 1024, f"({size} bytes)")
        out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                              "stream=width,height", "-of", "csv=p=0", sheet],
                             capture_output=True, text=True, check=True)
        w, h = (int(x) for x in out.stdout.strip().split(","))
        check("keyframes.jpg is 1004x886", (w, h) == (1004, 886), f"({w}x{h})")

    check("main.py exists", os.path.isfile(main_py))
    if os.path.isfile(main_py):
        src = open(main_py, encoding="utf-8").read()
        imports = set(re.findall(r"^(?:import|from)\s+([a-zA-Z_][a-zA-Z0-9_]*)",
                                 src, re.M))
        stdlib = set(sys.stdlib_module_names)
        check("main.py stdlib-only", imports <= stdlib, f"(imports: {sorted(imports)})")
        check("main.py copies keyframes.jpg to /output/entry.png",
              "keyframes.jpg" in src and "entry.png" in src
              and "MAKEFUN_OUTPUT_DIR" in src)

    check("generate.py exists (video source)",
          os.path.isfile(os.path.join(HERE, "generate.py")))
    check("README has the 3 make.fun badges",
          "make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c"
          in open(os.path.join(HERE, "README.md"), encoding="utf-8").read()
          if os.path.isfile(os.path.join(HERE, "README.md")) else False)
    check("README has referral code y12bs3e6",
          "y12bs3e6" in open(os.path.join(HERE, "README.md"), encoding="utf-8").read()
          if os.path.isfile(os.path.join(HERE, "README.md")) else False)
    check("LICENSE exists", os.path.isfile(os.path.join(HERE, "LICENSE")))
    check(".makefun/owner.json exists",
          os.path.isfile(os.path.join(HERE, ".makefun", "owner.json")))
    check("no still-*.png files in repo",
          not [f for f in os.listdir(HERE) if re.match(r"still-\d+\.png$", f)])
    check("exactly one entrypoint (main.py, no main.ts)",
          os.path.isfile(main_py)
          and not os.path.isfile(os.path.join(HERE, "main.ts")))

    print(f"\n{PASS} passed, {FAIL} failed")
    sys.exit(1 if FAIL else 0)


if __name__ == "__main__":
    main()
