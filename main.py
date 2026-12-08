#!/usr/bin/env python3
"""One Packet, One Genius Upgrade — make.fun entry (program/v1).

Writes exactly one vivid sentence to ``entry.txt`` inside the output
directory: a single real upgrade that turns a packet of instant noodles
into a restaurant-grade bowl.

The upgrade: brown butter whisked with white miso, swirled through the
packet broth — the miso-butter trick behind Sapporo-style ramen. Butter
browned until nutty, miso for salty-sweet depth; the noodles come out
glossy, rich, and faintly sweet. Two pantry staples, one pan, tonight.

Deterministic, standard library only, no network access. The output
directory comes from ``MAKEFUN_OUTPUT_DIR`` (default ``/output``), with
``./output`` as a local fallback when ``/output`` cannot be created.
"""

import os
import sys

ENTRY = (
    "Brown a knob of butter until it smells nutty, whisk in white miso, "
    "and swirl it through the packet broth until the noodles turn glossy, "
    "rich, and faintly sweet."
)

MIN_LENGTH = 1
MAX_LENGTH = 180


def resolve_output_dir() -> str:
    """Pick the output directory, creating it if needed."""
    requested = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(requested, exist_ok=True)
        return requested
    except OSError:
        fallback = "./output"
        os.makedirs(fallback, exist_ok=True)
        return fallback


def validate(text: str) -> None:
    """Enforce the sealed gate: UTF-8, 1-180 chars, non-blank, one sentence."""
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(f"entry length {len(text)} outside {MIN_LENGTH}-{MAX_LENGTH}")
    if not text.strip():
        raise ValueError("entry must not be whitespace only")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable


def main() -> int:
    validate(ENTRY)
    output_dir = resolve_output_dir()
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"wrote: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
