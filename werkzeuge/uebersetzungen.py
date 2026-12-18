#!/usr/bin/env python3
"""Add the texts of uebersetzungen.json to the Nightscout translation files.

Usage: python3 uebersetzungen.py <uebersetzungen.json> <nightscout folder>
Existing texts are kept. Only missing keys are added.
"""
import json
import sys
from pathlib import Path

extra = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
root = Path(sys.argv[2]) / "translations"
for name, texts in extra.items():
    path = root / name
    data = json.loads(path.read_text(encoding="utf-8"))
    added = [key for key in texts if key not in data]
    for key in added:
        data[key] = texts[key]
    path.write_text(json.dumps(data, ensure_ascii=False, indent=4) + "\n", encoding="utf-8")
    print(f"{name}: {len(added)} added")
