#!/usr/bin/env python3
"""Build the Kimi plugin bundle from the kimi/ source directory."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

SOURCE = Path(__file__).resolve().parent
OUTPUT = SOURCE.parent / "dist" / "vuz-report-builder.kplugin"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with ZipFile(OUTPUT, "w", compression=ZIP_DEFLATED) as bundle:
    for path in sorted(SOURCE.rglob("*")):
        if not path.is_file() or path.name == Path(__file__).name:
            continue
        if "__pycache__" in path.parts or path.suffix == ".pyc":
            continue
        bundle.write(path, path.relative_to(SOURCE).as_posix())

print(OUTPUT)
