#!/usr/bin/env python3
"""Write the product-photo prompt formula entry to entry.txt.

Stdlib only. The entry text is a reusable fill-in prompt formula plus
one filled example, kept under the competition's 780-character gate
and the brief's 120-word limit.
"""

import os
import sys

ENTRY = """FORMULA (swap [product] only):
Studio e-commerce photo of single [product: material/color/detail], centered on [surface: white acrylic], seamless [backdrop: warm-white], [angle: 3/4 eye-level], [lens: 85mm f/8], [light: softbox top-left, reflector right], soft shadow, true color, crisp label, [mood: clean premium minimal], square crop, fills 80% frame. Negative: no hands, text, watermark, blur, glare, clutter, warped logo.
EXAMPLE:
Studio e-commerce photo of single matte teal steel bottle, black cap, centered on white acrylic, seamless warm-white, 3/4 eye-level, 85mm f/8, softbox top-left, reflector right, soft shadow, true color, crisp label, clean premium minimal, square crop, fills 80% frame. Negative: no hands, text, watermark, blur, glare, clutter, warped logo."""


def candidate_paths():
    """Yield output paths in priority order, without duplicates."""
    seen = set()
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = os.path.join(env_dir, "entry.txt")
        seen.add(path)
        yield path
    if "/output/entry.txt" not in seen:
        yield "/output/entry.txt"
    script_dir = os.path.dirname(os.path.abspath(__file__))
    fallback = os.path.join(script_dir, "entry.txt")
    if fallback not in seen:
        yield fallback


def main():
    for path in candidate_paths():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(ENTRY)
            return 0
        except OSError:
            continue
    return 1


if __name__ == "__main__":
    sys.exit(main())
