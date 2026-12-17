"""Deterministic entry writer.

Builds one fixed sentence from ordered fragments and stores it
at the harness output path. Standard library only, no network,
no randomness, no clock or environment dependence.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The sentence is kept as small named pieces so its rhythm is
# explicit: claim, reason, escalation, punchline.
FRAGMENTS = (
    "I wrote 'works on my machine' because my machine ",
    "is the only witness that it ever worked, ",
    "and it just lawyered up and stopped talking.",
)


def compose() -> str:
    """Join the fragments into the single finished line."""
    return "".join(FRAGMENTS)


def emit(text: str) -> None:
    """Write text verbatim, creating the output directory first."""
    if not text or "\n" in text:
        raise ValueError("entry must be one non-empty line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")


def main() -> None:
    emit(compose())


if __name__ == "__main__":
    main()
