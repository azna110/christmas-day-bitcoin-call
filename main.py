# Christmas Day Bitcoin Call — make.fun entry.
#
# A deterministic program (no clock, no randomness, no network): it writes
# one fixed English Bitcoin outlook to /output/entry.txt. The text is a
# tight analysis of where BTC stands on 8 December 2026, the drivers that
# matter into Christmas Day, and one price call with a range and a stated
# confidence. Local run: MAKEFUN_OUTPUT_DIR=out python3 main.py

import os

ENTRY = (
    "Bitcoin trades near $47,800 on 8 Dec, down ~20% in a week and 47% in "
    "2026, after crashing to $40,800 on 6 Dec — its lowest since Jan 2024 — "
    "then rebounding ~19% as quantum-encryption fears eased. The weekly "
    "close ($46,390) held above the low, but the daily trend stays bearish "
    "below the $50,550 pivot. Into Christmas, three drivers matter: whether "
    "$40,800 holds as the floor, this week's FOMC decision and thin "
    "year-end liquidity, and whether the rally clears $48,700 resistance. "
    "Base case: the washout low holds and dip-buying grinds BTC higher into "
    "quiet holiday trading. Call: $52,000 on Christmas Day 2026, range "
    "$44,000–$56,000, confidence 55%. Wrong if BTC closes a day under "
    "$40,800, or a hawkish Fed surprise breaks $44,000."
)


def main():
    # The gate allows 1 to 800 characters of UTF-8 text; refuse to emit
    # anything outside it rather than submit an invalid entry.
    assert 1 <= len(ENTRY) <= 800, f"entry is {len(ENTRY)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
