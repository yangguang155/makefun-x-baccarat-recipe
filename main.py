#!/usr/bin/env python3
"""Entry program: writes the recipe entry to /output/entry.txt."""

import os

ENTRY = (
    "Amber Saffron, inspired-by (10 ml): 6 ml perfumer's alcohol; 1.2 ml "
    "ambroxan 10% in DPG; 0.8 ml amberwood accord; 0.5 ml saffron accord; "
    "0.4 ml jasmine absolute 10%; 0.3 ml cedarwood; 0.2 ml fir balsam; "
    "0.2 ml ethyl maltol 5% for sugar-cane sweetness; 0.1 ml oakmoss 10%; "
    "0.1 ml ambergris accord; 1.2 ml DPG. Add base first, then heart, "
    "saffron and jasmine last; swirl, seal, macerate dark 3 weeks, shaking "
    "weekly. Dilute to about 18% perfume oil in alcohol if too strong, rest "
    "1 week more. Spray once on chest, not clothes; store cool and dark. "
    "Patch-test first; this is an original approximation, not the "
    "commercial formula."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
