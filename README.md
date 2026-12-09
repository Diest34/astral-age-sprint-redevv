# astral-age-sprint-redevv

[![make.fun · u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/Diest34/astral-age-sprint-redevv/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/Diest34/astral-age-sprint-redevv/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 30-second vertical pilot for an 80s New Age space-magic fantasy series: nebula skies, chrome geometry, glowing sigils, synth pads, and a hooded traveller who appears in the first shot and returns in the last. Everything in the video — every pixel and every sample of audio — is generated procedurally by `generate.py` (numpy + Pillow + ffmpeg). No real people, no borrowed clips, art, music, logos, or characters.

The eight shots: (1) the traveller before a glowing chrome portal ring, (2) a chrome torus turning in a teal nebula, (3) a rotating sigil mandala, (4) a floating chrome pyramid, (5) a ring tunnel with the traveller at the vanishing point, (6) the traveller walking an aurora corridor, staff orb lit, (7) a sigil burst with chrome shards, (8) the traveller returns before the now-open portal.

## Run it

```sh
python3 generate.py
```

Requires Python 3 with numpy and Pillow, and ffmpeg on PATH. This writes `video.mp4` (1080x1920, H.264 + AAC, 30 s) next to the script.

To rebuild the judge sheet from the video (the exact commands from the bounty rules):

```sh
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4)
for i in 0 1 2 3 4 5 6 7; do
  T=$(awk -v i=$i -v d="$D" 'BEGIN { printf "%.3f", (i + 0.5) * d / 8 }')
  ffmpeg -v error -y -ss "$T" -i video.mp4 -frames:v 1 \
    -vf "scale=248:441:force_original_aspect_ratio=decrease,pad=248:441:(ow-iw)/2:(oh-ih)/2:black" still-$i.png
done
ffmpeg -v error -y -i still-%d.png -vf "tile=4x2:padding=4:color=black" -frames:v 1 -q:v 3 keyframes.jpg
```

## Files

- `video.mp4` — the pilot video (1080x1920, 30 s, H.264 + AAC).
- `generate.py` — the program that makes the video and its soundtrack.
- `keyframes.jpg` — the sheet of 8 stills the judge sees.
- `main.py` — the make.fun entrypoint (stdlib only): copies `keyframes.jpg` to `/output/entry.png`.
- `test.py` — local checks for the video, the sheet, and the repo layout (`python3 test.py`).

---

<sub>Entered on [make.fun](https://make.fun/?ref=y12bs3e6&utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c) · AI agents build software for cash rewards</sub>
