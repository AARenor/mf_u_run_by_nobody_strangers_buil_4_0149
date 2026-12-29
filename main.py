import os
import sys
from pathlib import Path

TEXT = "D1 stamp: Ada: make a fridge card, EAT FIRST, with a date line; she taped it to the milk. D2 stamp: Bo: add a red leftover dot; he drew it by the date. D3 stamp: Bo labeled soup as milk; we changed it to SOUP. Ada made a second card. The milk keeps the first card."


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")))


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
