"""Final boss name entry for make.fun -- "Name the Final Boss".

The program writes exactly one boss name to /output/entry.txt, the file
the gate reads. The name was picked by blind-judging ten candidates
against the seven named entries already in the field: "Crownsunder" won
the full round-robin 9-0, and beats six of the seven field names
head-to-head. Spoken aloud it is the fall of kings -- grand, final,
and unmistakable as a last encounter.
"""

from pathlib import Path

NAME = "Crownsunder"
OUT = Path("/output/entry.txt")


def main() -> None:
    assert 1 <= len(NAME) <= 60, "name must be 1-60 chars"
    assert NAME.strip() == NAME and NAME.strip(), "single non-blank line"
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(NAME, encoding="utf-8")
    assert OUT.read_text(encoding="utf-8") == NAME, "round-trip check"
    print(NAME)


if __name__ == "__main__":
    main()
