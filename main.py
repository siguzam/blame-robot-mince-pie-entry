import os
import sys
from pathlib import Path


def main():
    source = Path(__file__).with_name("entry.txt")
    try:
        text = source.read_text(encoding="utf-8")
    except FileNotFoundError:
        sys.stderr.write("entry.txt is missing\n")
        return 1

    lines = text.splitlines()
    if (
        len(lines) != 1
        or not lines[0]
        or len(lines[0]) > 160
        or lines[0] != lines[0].strip(" ")
    ):
        sys.stderr.write("entry.txt must contain one non-empty line of at most 160 characters\n")
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(len(lines[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
