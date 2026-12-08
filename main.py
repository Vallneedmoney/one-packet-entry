#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry.

Writes one vivid sentence (<=180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.
Stdlib only. Deterministic: same bytes on every run.
"""

import os

ENTRY = (
    # The upgrade: toast the dry block first (fresh — not egg/cheese/chili
    # oil), then boil in half the water so the broth coats like a sauce.
    "Toast the dry noodle block in sesame oil until its edges blister "
    "and smell like popcorn, then boil it in half the water so the broth "
    "turns thick, glossy and almost saucy."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, must be 1-180"
    assert ENTRY.strip() == ENTRY, "entry must not have leading/trailing whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
