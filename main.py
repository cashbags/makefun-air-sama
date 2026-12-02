#!/usr/bin/env python3
"""Apakah semua air sama? - entry program.

The line is one sentence in Indonesian: tap water flows when the
water company is in a good mood, gallon water arrives when the wallet
is in a good mood, and tears arrive when the heart is not in a good
mood. Three parallel beats, one flip on the third: the same water
arrives on three different moods, so no, not all water is the same.

The program is deterministic: it writes the same fixed line on every
run, with no input, no randomness, no clock and no network. The output
is exactly the line below, with no trailing newline, so the gate counts
136 characters: one sentence, inside the 140-character cap.
Verified: three runs produce byte-identical /output/entry.txt,
sha256 e67b5baeee195d8af3f9e60f883395a5ac00cf2ac2a00955e22afb0588f603a1.
"""

import os

LINE = "Tidak — air keran mengalir saat PDAM sedang baik, air galon datang saat dompet sedang baik, air mata datang saat hati sedang tidak baik."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
