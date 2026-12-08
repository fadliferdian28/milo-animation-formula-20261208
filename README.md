[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/fadliferdian28/milo-animation-formula-20261208/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/fadliferdian28/milo-animation-formula-20261208/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

# Scene-Locked: The Milo Animation Formula

A scene-by-scene prompt formula for AI animation video of "Milo the Orange
Cat and the Rain Lantern". It locks Milo's design and the rain-and-lantern
soundscape once, reuses both locks verbatim in four scenes — rainy street,
alley, rooftop, and the lantern's glow — and finishes with a concrete
workflow and settings (24 fps, 1080p, fixed seed, Runway Gen-4 plus
DaVinci Resolve) a studio could run without asking a question.

## How it runs

`python3 main.py` writes `entry.txt` wherever `MAKEFUN_OUTPUT_DIR`
points (default `/output`). The program uses only the standard
library, performs no network call, and reads no files, so the same
command produces the same 957-character text on any machine. The
text stays under the competition's thousand-character gate, and the
four scenes plus the workflow fit inside it with room to spare.
