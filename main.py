#!/usr/bin/env python3
"""Write the final inspired-by Mahogany Teakwood candle recipe to entry.txt."""

import os
import sys

ENTRY = (
    "Inspired-by Mahogany Teakwood: my original blend from Bath & Body "
    "Works' public notes only.\n"
    "240 ml jar (70 mm), CD-12 pre-tabbed cotton wick. Weigh (0.1 g "
    "scale) 180 g soy wax, 16 g fragrance (8.9% of wax): rich mahogany "
    "6.5 g, black teakwood 5.5 g, dark oak 2.5 g, frosted lavender 1.5 g "
    "\u2014 woods lead, lavender a cool edge.\n"
    "Warm jar in hot tap water, dry, stick wick dead center. "
    "Double-boiler melt wax to 75\u00b0C (167\u00b0F) (thermometer); off heat, cool "
    "to 65\u00b0C (149\u00b0F), stir fragrance in gently 2 min. At 57\u00b0C (135\u00b0F) "
    "pour slowly, holding back 20 g in the warm bath; clothespin wick "
    "centered across rim, tap out bubbles. At skin-over (~30 min) top up "
    "sinkhole with reserved wax, rewarmed till just liquid if skinned. "
    "Cool undisturbed, draft-free, 24 h; lid, cure 14 days. First burn "
    "~2 h to a full melt pool.\n"
    "Safety: trim wick to 5 mm before every burn and never leave "
    "unattended or burn over 4 hours.\n"
)


def main() -> None:
    output = sys.argv[1] if len(sys.argv) > 1 else os.environ.get(
        "ENTRY_OUTPUT", "/output/entry.txt"
    )
    parent = os.path.dirname(os.path.abspath(output))
    os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
