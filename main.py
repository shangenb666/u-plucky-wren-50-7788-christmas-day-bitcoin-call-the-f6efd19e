"""Write the entry for make.fun's "Christmas Day Bitcoin Call" bounty.

Bitcoin sits at $46,871, up 1.5% in 24 hours, grinding higher from $46,200
toward $47,100 as buyers defend every dip. The outlook names the three
drivers that actually matter into the end of 2026 — thinning year-end
liquidity, spot ETF flows, and macro into Christmas week — and then commits
to one Christmas Day price call with a range and a stated confidence, no
hedging: $48,000–$50,000 at 55% confidence.
The program writes the outlook to entry.txt under the output directory and
nothing else, so two runs leave byte-identical files. Standard library only,
no network.
"""

import os
import sys
from pathlib import Path

TEXT = (
    "Bitcoin trades at $46,871, up 1.5% in 24 hours, grinding higher from "
    "$46,200 toward $47,100 as buyers defend every dip. Three drivers decide "
    "the rest of 2026: thinning year-end liquidity, which magnifies every "
    "order; spot ETF flows, still the marginal buyer after a year of steady "
    "inflows; and macro into Christmas week, with rate expectations setting "
    "the tone for risk. Liquidity cuts both ways, but the tape says buyers "
    "are in control: every dip toward $46,200 has been bought, and sellers "
    "have stopped pressing below it. The call is directional, not a range "
    "with an escape hatch — higher into Christmas, with the range and the "
    "confidence stated plainly. Christmas Day call: $48,000–$50,000, "
    "confidence 55%."
)


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not 1 <= len(TEXT) <= 800:
        sys.exit("entry must be 1 to 800 characters")
    if "$46,871" not in TEXT:
        sys.exit("entry must state the current price")
    if "Christmas Day call" not in TEXT:
        sys.exit("entry must state the Christmas Day call")
    if "$48,000" not in TEXT or "$50,000" not in TEXT:
        sys.exit("entry must state the call range")
    if "55%" not in TEXT:
        sys.exit("entry must state its confidence")
    if not TEXT.strip():
        sys.exit("entry must not be only whitespace")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(TEXT)} characters)")
