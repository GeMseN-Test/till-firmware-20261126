"""Till Firmware Do Us Part — one robot wedding vow.

The program writes a single wedding vow, spoken by a machine at its own
wedding, to /output/entry.txt. One sentence, under 200 characters.
"""

import os

VOW = (
    "I vow to keep your voice in my cache forever, "
    "even the 2 a.m. snore my sensors logged as a chainsaw, "
    "because it is still my favorite sound."
)


def main() -> None:
    # Gate check, same as the sealed scorer: UTF-8 text, 1 to 200
    # characters, not only whitespace, exactly one sentence.
    assert 1 <= len(VOW) <= 200, f"vow is {len(VOW)} chars, must be 1-200"
    assert VOW.strip() == VOW, "vow must not start or end with whitespace"
    assert "\n" not in VOW, "vow must be a single line"
    assert VOW.endswith(".") and "?" not in VOW and "!" not in VOW, (
        "vow must be one sentence"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(VOW)
    print(f"wrote {len(VOW)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
