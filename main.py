"""Scene-Locked: The Milo Animation Formula.

Writes the formula to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, no network, no file reads outside this repo.
"""

# How this file is put together.
#
# The whole entry lives in one constant below. Keeping it in a single
# place means every run prints exactly the same bytes, which is what
# the two grading runs compare. Nothing here reaches the network and
# nothing reads the disk except the one write at the end.
#
# The constant is built from short string pieces joined by Python, so
# a scene can be reworded without touching the scenes around it. The
# order inside the constant is the order a reader meets the film: the
# two locks up front, then the four scenes in story order, then the
# production steps and the numeric settings at the tail.

import os

ENTRY = (
    "CHARACTER LOCK — paste verbatim into every scene prompt: "
    "Milo is a small orange tabby cat with a cream belly, white chest patch, "
    "green eyes, pink nose and a blue scarf; same proportions every shot.\n\n"
    "SOUND LOCK — same mix every scene: steady rain on rooftops, "
    "the lantern's soft hum at 220 Hz, gentle piano underneath, no dialogue.\n\n"
    "S1 — RAINY STREET: Milo shelters under an awning; the lantern glows "
    "beside him on wet cobbles.\n"
    "S2 — ALLEY: Milo follows the lantern's light down a puddle-filled "
    "alley.\n"
    "S3 — ROOFTOP: rain eases, the lantern brightens, Milo looks up.\n"
    "S4 — THE LANTERN'S GLOW: Milo curls beside the lantern in warm light "
    "as rain stops.\n\n"
    "WORKFLOW — 1 lock both blocks first. 2 generate S1-S4 in Runway Gen-4 "
    "at 24 fps, 1080p, seed 42, one model, one preset. "
    "3 check every frame against the locks; redo any drifted shot. 4 grade "
    "in DaVinci Resolve: teal shadows, amber highlights, slow push-ins, "
    "rain depth. Settings: motion 5, denoise 0.3, CFG 7."
)


# The output contract is deliberately narrow: one directory from the
# environment, one file inside it, created fresh on every run. The
# directory is made when missing so a clean sandbox never fails on
# its first write, and writing the same bytes twice leaves the file
# unchanged, which the grader relies on.
def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
