#!/usr/bin/env python3
"""Write one killer excuse for missing a deadline to /output/entry.txt.

Deterministic, stdlib only, no network. The line is a single sentence,
specific and sayable out loud: three escalating failures, then a sharp
turn at the end. Revised twice: tightened "my Wi-Fi" to "the Wi-Fi",
then sharpened the ending from "out of spite" to "just to watch me
suffer".
"""

import os

SENTENCE = (
    "I was three minutes from submitting when the Wi-Fi died, my hotspot "
    "died, and my neighbour changed his password just to watch me suffer."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
