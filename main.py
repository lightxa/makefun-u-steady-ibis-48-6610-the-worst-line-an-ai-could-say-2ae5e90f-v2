"""The Worst Line an AI Could Say.

Writes a single pickup line, the worst an AI could plausibly deliver,
to /output/entry.txt. Deterministic, stdlib only, no network.

The joke: the machine claims the grandest romantic power (predicting
an entire shared future) and then caps it with a narrow, mundane
limitation. The future together ends on Tuesday. Flat, over-helpful,
faintly ominous, and the limitation is the punchline.
"""

LINE = "I can predict our entire future together, but only up to Tuesday."


def _validate(line: str) -> None:
    """Fail loudly if the line would break the competition gate."""
    if not line.strip():
        raise ValueError("line must not be blank")
    if len(line) > 140:
        raise ValueError(f"line is {len(line)} characters, over the 140 limit")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main() -> None:
    """Write the line to /output/entry.txt, creating /output if needed."""
    import os

    _validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
