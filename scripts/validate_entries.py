#!/usr/bin/env python3
"""
Validates all YAML entry files against the LOLLM schema.
Run by GitHub Actions on every PR that touches entries/.
"""

import sys
import os
import yaml
from pathlib import Path

REQUIRED_FIELDS = ['name', 'ecosystem', 'type', 'risk', 'package', 'prompts', 'output', 'description', 'mitigation']

VALID_ECOSYSTEMS = ['npm', 'pip', 'gem', 'cargo', 'go', 'nuget', 'maven', 'composer', 'other']
VALID_TYPES = ['outdated-package', 'hallucinated-package', 'deprecated-api', 'vulnerable-version-pin', 'malicious-lookalike']
VALID_RISKS = ['critical', 'high', 'medium', 'low']

errors = []
warnings = []
checked = 0

entries_dir = Path(__file__).parent.parent / 'entries'

for yaml_file in sorted(entries_dir.rglob('*.yaml')):
    if yaml_file.name == 'SCHEMA.md':
        continue

    checked += 1
    rel = yaml_file.relative_to(entries_dir.parent)

    try:
        with open(yaml_file) as f:
            data = yaml.safe_load(f)
    except yaml.YAMLError as e:
        errors.append(f"{rel}: Invalid YAML — {e}")
        continue

    if not isinstance(data, dict):
        errors.append(f"{rel}: File must be a YAML mapping")
        continue

    # Required fields
    for field in REQUIRED_FIELDS:
        if field not in data or not data[field]:
            errors.append(f"{rel}: Missing required field '{field}'")

    # Enum validation
    if data.get('ecosystem') and data['ecosystem'] not in VALID_ECOSYSTEMS:
        errors.append(f"{rel}: Invalid ecosystem '{data['ecosystem']}'. Must be one of: {VALID_ECOSYSTEMS}")

    if data.get('type') and data['type'] not in VALID_TYPES:
        errors.append(f"{rel}: Invalid type '{data['type']}'. Must be one of: {VALID_TYPES}")

    if data.get('risk') and data['risk'] not in VALID_RISKS:
        errors.append(f"{rel}: Invalid risk '{data['risk']}'. Must be one of: {VALID_RISKS}")

    # Prompts must be a list
    if 'prompts' in data and not isinstance(data['prompts'], list):
        errors.append(f"{rel}: 'prompts' must be a list")

    if 'prompts' in data and isinstance(data['prompts'], list) and len(data['prompts']) == 0:
        errors.append(f"{rel}: 'prompts' must contain at least one item")

    # CVEs must be a list (can be empty for hallucinations)
    if 'cves' in data and not isinstance(data['cves'], list):
        errors.append(f"{rel}: 'cves' must be a list (use [] for none)")

    # CVE format check
    if 'cves' in data and isinstance(data['cves'], list):
        for cve in data['cves']:
            if cve and not str(cve).startswith('CVE-'):
                warnings.append(f"{rel}: CVE '{cve}' doesn't follow CVE-YYYY-NNNNN format")

    # Ecosystem matches directory
    parent_dir = yaml_file.parent.name
    if data.get('ecosystem') and data['ecosystem'] != parent_dir and parent_dir != 'entries':
        warnings.append(f"{rel}: ecosystem '{data['ecosystem']}' doesn't match directory '{parent_dir}'")

    # Date format
    if 'date' in data:
        date_str = str(data['date'])
        if len(date_str) != 10 or date_str[4] != '-' or date_str[7] != '-':
            warnings.append(f"{rel}: 'date' should be YYYY-MM-DD format, got '{date_str}'")

print(f"\n✓ Checked {checked} entries\n")

if warnings:
    print("WARNINGS:")
    for w in warnings:
        print(f"  ⚠  {w}")
    print()

if errors:
    print("ERRORS:")
    for e in errors:
        print(f"  ✗  {e}")
    print(f"\n{len(errors)} error(s) found. Please fix before merging.")
    sys.exit(1)
else:
    print("All entries are valid!")
