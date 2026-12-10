#!/usr/bin/env python3
"""Write one short DIY Sauvage-inspired recipe to /output/entry.txt."""

import os

ENTRY = """Sauvage at Home: Bergamot-Pepper Ambroxan (inspired-by original). Makes 10 ml at 15%.
With a 1 ml syringe measure: Calabrian bergamot FCF EO 0.50 ml (top); lavender EO 0.30 ml, Sichuan pepper EO 0.10 ml, star anise EO 0.05 ml (heart); ambroxan 10% in DPG 0.45 ml, vanilla absolute 10% in DPG 0.10 ml (base). Concentrate = 1.50 ml.
Mix in glass: base first, then heart, bergamot last; swirl 1 minute. Seal and macerate 7 days dark and cool, shake daily. Add 8.50 ml perfumer's alcohol (95% ethanol), seal and macerate 14 more days; chill 2 hours, coffee-filter, rest 48 hours before use. Expect bright bergamot, peppered lavender, then warm ambroxan-vanilla drydown.
Safety: patch-test inner elbow, wait 24 hours; stop if irritated. Ethanol is flammable - no flames/heat, ventilate well, wear gloves, never ingest. Label/date; store upright, dark and cool, away from children."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
