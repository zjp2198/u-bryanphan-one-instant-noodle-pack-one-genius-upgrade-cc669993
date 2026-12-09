#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence -- the one best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl --
to /output/entry.txt (1-180 characters, UTF-8).
"""

import os

ENTRY = (
    "Halve a jammy six-minute egg over the steaming bowl and let its molten "
    "gold yolk bleed into the broth, turning a 50-cent packet into silky, "
    "restaurant-grade ramen."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
