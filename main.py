from pathlib import Path
import os
import shutil
import sys

source = Path(__file__).resolve().with_name("entry.txt")
try:
    content = source.read_text(encoding="utf-8")
except FileNotFoundError:
    raise SystemExit(1)

lines = content.splitlines()
if len(lines) != 1 or not lines[0] or len(lines[0]) > 160:
    raise SystemExit(1)
entry = lines[0]
if entry != entry.strip(" "):
    raise SystemExit(1)

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
output_dir.mkdir(parents=True, exist_ok=True)
shutil.copyfile(source, output_dir / "entry.txt")
print(len(entry))
