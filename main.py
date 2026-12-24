"""Write the one-line pitch for the make.fun tagline contest."""

from pathlib import Path

TAGLINE = (
    "My agent skips coffee and standups, ships the code, "
    "and wins make.fun bounties while you sleep."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TAGLINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
