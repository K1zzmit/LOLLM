#!/usr/bin/env python3
"""
Checks for duplicate entries (same package + type combination).
Run by GitHub Actions on every PR.
"""

import sys
import yaml
from pathlib import Path
from collections import defaultdict

entries_dir = Path(__file__).parent.parent / 'entries'
seen = defaultdict(list)
errors = []

for yaml_file in sorted(entries_dir.rglob('*.yaml')):
    try:
        with open(yaml_file) as f:
            data = yaml.safe_load(f)
        if not isinstance(data, dict):
            continue
        key = f"{data.get('ecosystem', '')}::{data.get('package', '')}::{data.get('type', '')}"
        seen[key].append(str(yaml_file.relative_to(entries_dir.parent)))
    except Exception:
        pass

for key, files in seen.items():
    if len(files) > 1:
        errors.append(f"Duplicate entry ({key}):\n    " + "\n    ".join(files))

if errors:
    print("DUPLICATE ENTRIES FOUND:")
    for e in errors:
        print(f"  ✗  {e}\n")
    sys.exit(1)
else:
    print(f"✓ No duplicates found across {sum(len(v) for v in seen.values())} entries")
