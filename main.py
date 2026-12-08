"""Scene-Locked: The Milo Animation Formula.

Writes the formula to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only, no network, no file reads outside this repo.
"""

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


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
