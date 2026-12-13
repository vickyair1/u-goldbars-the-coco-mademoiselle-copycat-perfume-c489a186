from pathlib import Path

ENTRY = 'SICILIAN DAWN, SHEER PATCHOULI (10ml roller)\nYou need: 10ml roller bottle, small funnel, 9ml fractionated coconut oil, dropper bottles of fragrance/essential oils below.\nBase first: 3 drops patchouli, 1 vetiver, 2 vanilla, 2 white musk.\nHeart: 5 May rose, 4 jasmine, 3 lychee.\nTop last: 6 Sicilian orange, 4 bergamot.\n1 Add oils to the empty roller in that order (30 drops total), swirling after each layer so the bright citrus lands on a finished base, not bare glass.\n2 Top up with coconut oil, cap, roll between palms 30 seconds.\n3 Rest 48 hours in a dark drawer; shake once daily. Patch-test on your wrist first.\nBright orange-bergamot opens, rose-jasmine-lychee blooms, then sheer patchouli, vetiver, vanilla and musk dry down clean. Too sharp? Add 1ml coconut oil. Roll on pulse points.'


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
