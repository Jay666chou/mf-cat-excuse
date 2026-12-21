"""Writes the cat's one-line excuse to /output/entry.txt."""

from pathlib import Path

EXCUSE = "The mug said 'World's Best Cat Owner'. I checked. The claim didn't hold up. Neither did the mug."


def write_excuse(destination: Path) -> None:
    # The line the judge will read.
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    write_excuse(Path("/output/entry.txt"))
