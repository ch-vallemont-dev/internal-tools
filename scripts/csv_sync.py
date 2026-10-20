#!/usr/bin/env python3
"""Synchronise les exports CSV patients depuis le partage fs01 vers le SI local."""
import shutil
import sys
from pathlib import Path

SRC = Path("/mnt/fs01-exports")
DST = Path("/var/lib/chv/si-exports")


def main() -> int:
    if not SRC.is_dir():
        print(f"source {SRC} inaccessible", file=sys.stderr)
        return 2
    DST.mkdir(parents=True, exist_ok=True)
    count = 0
    for csv_path in SRC.glob("*.csv"):
        if csv_path.stat().st_size == 0:
            continue
        dst = DST / csv_path.name
        shutil.copy2(csv_path, dst)
        count += 1
    print(f"{count} fichier(s) CSV synchronises")
    return 0


if __name__ == "__main__":
    sys.exit(main())
