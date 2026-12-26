#!/usr/bin/env python3
"""The houseplant's excuse, in exactly one sentence.

Voice: a guilty, silent plant pleading as a petty, wounded,
absurdly dignified comedian. The joke stacks three survived
indignities (singing, repotting, being called basically plastic)
against the one fatal insult, a fortnight of cold tea from the
neighbour, and lands on death as the sensible option. Specific,
quotable, and it ends on the twist rather than explaining it.
"""

from pathlib import Path

EXCUSE = (
    "In my defence, I survived your singing, your repotting and "
    "being called 'basically plastic'; it was a fortnight of your "
    "neighbour watering me with cold tea that made death look sensible."
)

OUTPUT = Path("/output/entry.txt")


def check(sentence: str) -> str:
    """Enforce the gate: one sentence, 1 to 200 characters."""
    if not 1 <= len(sentence) <= 200:
        raise ValueError(f"sentence is {len(sentence)} characters")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("not a single sentence")
    return sentence


def write_entry(sentence: str) -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(sentence + "\n", encoding="utf-8")


def main() -> None:
    sentence = check(EXCUSE)
    write_entry(sentence)
    print(sentence)


if __name__ == "__main__":
    main()
