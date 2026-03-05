#!/usr/bin/env python3
"""
Build script: reads all entries/*.yaml files and injects them as JSON
into site/index.html, producing site/dist/index.html ready to deploy.

Usage: python scripts/build.py
"""

import json
import yaml
import shutil
from pathlib import Path
from datetime import date

ROOT = Path(__file__).parent.parent
ENTRIES_DIR = ROOT / 'entries'
SITE_DIR = ROOT / 'site'
DIST_DIR = ROOT / 'site' / 'dist'


def load_entries():
    entries = []
    for yaml_file in sorted(ENTRIES_DIR.rglob('*.yaml')):
        if yaml_file.suffix != '.yaml':
            continue
        with open(yaml_file) as f:
            data = yaml.safe_load(f)
        if not isinstance(data, dict):
            continue
        # Normalise date to string
        if 'date' in data and isinstance(data['date'], date):
            data['date'] = data['date'].isoformat()
        # Ensure lists
        for field in ('cves', 'llms', 'references', 'tags', 'prompts'):
            if field not in data:
                data[field] = []
        entries.append(data)
    # Sort: newest first
    entries.sort(key=lambda e: e.get('date', ''), reverse=True)
    return entries


def build():
    DIST_DIR.mkdir(parents=True, exist_ok=True)

    entries = load_entries()
    print(f"Loaded {len(entries)} entries")

    json_data = json.dumps(entries, indent=2)

    template = (SITE_DIR / 'index.html').read_text()

    # Replace the inline ENTRIES constant with the real data
    marker = 'const ENTRIES = ['
    start = template.index(marker)
    # Find the matching closing ];
    depth = 0
    i = start + len(marker) - 1
    while i < len(template):
        if template[i] == '[':
            depth += 1
        elif template[i] == ']':
            depth -= 1
            if depth == 0:
                break
        i += 1
    end = i + 1  # include the ]

    # Find the semicolon
    if template[end] == ';':
        end += 1

    new_template = template[:start] + f'const ENTRIES = {json_data};' + template[end:]

    out = DIST_DIR / 'index.html'
    out.write_text(new_template)
    print(f"Built → {out}")
    print(f"  {len(entries)} entries across {len(set(e['ecosystem'] for e in entries))} ecosystems")


if __name__ == '__main__':
    build()
