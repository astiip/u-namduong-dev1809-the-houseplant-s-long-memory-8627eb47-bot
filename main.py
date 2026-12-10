"""The Houseplant's Long Memory: one line, the note the plant leaves.

Writes a single line to /output/entry.txt: the houseplant's
passive-aggressive note to the person who forgot to water it.
Polite on the surface, cutting underneath, one concrete detail
(the leaves keeping count), no setup, no explanation.
"""

from pathlib import Path

# One line, 93 characters: inside the 1-200 gate, no padding.
LINE = (
    "Take your time \u2014 my leaves have been keeping count since Tuesday, "
    "and they\u2019re very patient."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
