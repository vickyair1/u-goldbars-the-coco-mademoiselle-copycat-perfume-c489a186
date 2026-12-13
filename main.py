#!/usr/bin/env python3
"""Write the Sicilian Dawn roller-perfume recipe to /output/entry.txt."""

from pathlib import Path

# Recipe lines are written verbatim, one per line, to the output file.
LINES = [
    "SICILIAN DAWN, SHEER PATCHOULI (10ml roller)",
    "You need: 10ml roller bottle, small funnel, 9ml fractionated coconut oil, dropper bottles of fragrance/essential oils below.",
    "Base first: 3 drops patchouli, 1 vetiver, 2 vanilla, 2 white musk.",
    "Heart: 5 May rose, 4 jasmine, 3 lychee.",
    "Top last: 6 Sicilian orange, 4 bergamot.",
    "1 Add oils to the empty roller in that order (30 drops total), swirling after each layer so the bright citrus lands on a finished base, not bare glass.",
    "2 Top up with coconut oil, cap, roll between palms 30 seconds.",
    "3 Rest 48 hours in a dark drawer; shake once daily. Patch-test on your wrist first.",
    "Bright orange-bergamot opens, rose-jasmine-lychee blooms, then sheer patchouli, vetiver, vanilla and musk dry down clean. Too sharp? Add 1ml coconut oil. Roll on pulse points.",
]


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text("\n".join(LINES) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
