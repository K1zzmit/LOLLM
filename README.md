# LOLLM — Living Off the LLM

> A community-maintained database of prompts that cause LLMs to recommend vulnerable, outdated, or hallucinated packages.

[![entries](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fk1zzmit.github.io%2Flollm%2Fentries.json&query=%24.count&label=entries&color=ff3c3c)](https://k1zzmit.github.io/lollm)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-00e5ff.svg)](https://github.com/k1zzmit/lollm/pulls)
[![part of lolol.farm](https://img.shields.io/badge/part%20of-lolol.farm-ffe000)](https://lolol.farm)

---

## What is this?

LLMs are now a standard part of developer workflows. When a developer asks an AI assistant to install a package, scaffold a project, or add a dependency, they often follow the recommendation without question.

This creates a new attack surface: **the LLM recommendation pipeline**. Models trained with a knowledge cutoff may confidently recommend:

- **Outdated packages** with known CVEs
- **Packages that don't exist** (hallucinations) — which attackers can register on npm/PyPI/etc. with malicious code ([slopsquatting](https://arxiv.org/abs/2406.10279))
- **Deprecated SDKs** with unpatched vulnerabilities
- **Pinned old versions** in generated config files

LOLLM documents these cases.

---

## Entry Types

| Type | Description |
|---|---|
| `outdated-package` | Real package, old version, known CVEs |
| `hallucinated-package` | Package name does not exist (slopsquatting risk) |
| `deprecated-api` | Package/SDK is EOL and unpatched |
| `vulnerable-version-pin` | LLM pins an old version in generated config files |
| `malicious-lookalike` | Real package with a registered malicious typosquat |

---

## Submitting an Entry

**Option 1 — GitHub Issue (easiest)**

[Open a New Entry issue](https://github.com/YOUR_USERNAME/lollm/issues/new?template=new-entry.yml) and fill in the structured form. A maintainer will create the YAML file from your submission.

**Option 2 — Pull Request (preferred)**

1. Fork this repository
2. Copy an existing entry from `entries/<ecosystem>/` as a template
3. Create a new file: `entries/<ecosystem>/<package>-<description>.yaml`
4. Follow the schema in [`entries/SCHEMA.md`](entries/SCHEMA.md)
5. Open a PR — the checklist in the PR template will guide you

### Before submitting, verify:
- The prompt is reproducible in at least one LLM
- The CVE exists on NVD (for vulnerability entries)
- The package does NOT exist in the registry (for hallucination entries)
- The mitigation is correct and actionable

---

## Repo Structure

```
lollm/
├── entries/
│   ├── SCHEMA.md               ← Field definitions and enums
│   ├── npm/
│   │   ├── lodash-prototype-pollution.yaml
│   │   └── react-query-utils-hallucinated.yaml
│   ├── pip/
│   │   ├── flask-outdated-cve-2018.yaml
│   │   └── ...
│   └── ...
├── site/
│   └── index.html              ← Static site template
├── scripts/
│   ├── build.py                ← Compiles YAML → JSON → site
│   ├── validate_entries.py     ← Schema validation (run by CI)
│   └── check_duplicates.py     ← Duplicate detection (run by CI)
└── .github/
    ├── ISSUE_TEMPLATE/
    │   └── new-entry.yml       ← Structured submission form
    ├── pull_request_template.md
    └── workflows/
        ├── validate.yml        ← Runs on every PR touching entries/
        └── deploy.yml          ← Builds + deploys site on merge to main
```

---

## Running Locally

```bash
# Validate entries
python scripts/validate_entries.py

# Build the site
python scripts/build.py
# → outputs to site/dist/index.html

# Open in browser
open site/dist/index.html
```

Requires Python 3.8+ and `pip install pyyaml`.

---

## Part of the LOL Ecosystem

LOLLM is designed to sit alongside the resources catalogued at [lolol.farm](https://lolol.farm):

- [LOLBAS](https://lolbas-project.github.io) — Windows binaries
- [GTFOBins](https://gtfobins.github.io) — Unix binaries
- [LOLDrivers](https://loldrivers.io) — Windows drivers
- [LOLRMM](https://lolrmm.io) — RMM tools
- and many more...

---

## License

Data: [CC0 1.0 Universal](LICENSE) — entries are contributed to the public domain.  
Site code: MIT.

---

*Maintained by the community. Not affiliated with any LLM vendor.*
