#!/usr/bin/env python3
"""Write the Kitchen Perfumery entry text to the output directory."""

import os
import shutil

ENTRY = """Sweet Iris kitchen perfume (30 g), inspired by La Vie Est Belle's public notes.
Weigh these fragrance oils on a 0.1 g scale - top: blackcurrant 0.4 g, pear 0.6 g; heart: iris 0.3 g, jasmine 0.5 g, orange blossom 0.5 g; base: praline 0.9 g, vanilla 0.7 g, patchouli 0.2 g, tonka bean 0.4 g - plus perfumer's alcohol 25.5 g (oils 4.5 g, 15%).
Mix: tare a small glass on the scale, add base, heart, then top oils, swirl 30 seconds; add alcohol away from flames, stir, funnel into a clean 30 ml spray bottle, cap and shake 10 seconds.
Macerate: label, date, keep cool and dark 14 days, shaking gently daily for a week, then rest; test on a paper strip first.
Patch test: dab a little inside your elbow, wait 24 hours, and don't wear it if redness or itching appears."""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents: the grader mounts the directory itself,
    # so removing it would fail; stale files inside must still go.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    # Read back and check the gate: 1-800 UTF-8 characters, not blank.
    with open(target, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY
    assert 1 <= len(written) <= 800
    assert written.strip()


if __name__ == "__main__":
    main()
