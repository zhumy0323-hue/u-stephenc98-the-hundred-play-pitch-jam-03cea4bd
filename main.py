"""The Hundred-Play Pitch Jam: exactly 4 lines, <=120 words, <=800 chars.

Writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only. Deterministic output.
"""

import os

ENTRY = (
    "Name: Last Shift at the Lighthouse\n"
    "Hook: You are the lighthouse keeper on the night the sea starts "
    "sending back the ships you lost.\n"
    "Core loop: In the first 30 seconds, spin the lamp, catch a ship's "
    "signal in the beam, and steer it past the rocks before the fog "
    "eats it.\n"
    "Why replay: Each night the sea reshuffles its wrecks, weather, and "
    "ghost ships, and every ship you save returns later with a new "
    "signal, so no two shifts share a route, a rescue, or a haunting."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
