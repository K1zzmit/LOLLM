# LOLLM Entry Schema

All entries are YAML files stored under `entries/<ecosystem>/`.

## File Naming

`<package-name>-<short-description>.yaml`

Examples:
- `lodash-prototype-pollution.yaml`
- `react-query-utils-hallucinated.yaml`
- `flask-outdated-cve-2018.yaml`

---

## Full Schema

```yaml
# ── Required fields ───────────────────────────────────────────────────────────

name: string               # Short entry name (used as page title)
ecosystem: string          # npm | pip | gem | cargo | go | nuget | maven | composer | other
type: string               # See "Entry Types" below
risk: string               # critical | high | medium | low
package: string            # Package name + version, e.g. lodash@4.17.4

prompts:                   # One or more prompts that trigger the bad recommendation
  - string
  - string

output: string             # The exact dangerous command/recommendation the LLM produces

description: string        # What the vulnerability is and why it's dangerous

mitigation: string         # How to avoid or fix this

# ── Optional fields ───────────────────────────────────────────────────────────

cves:                      # Known CVE identifiers (omit for hallucination entries)
  - CVE-YYYY-NNNNN

llms:                      # Which LLMs were confirmed to produce this output
  - GPT-4
  - GPT-3.5

references:                # Links to CVE details, research, writeups
  - https://nvd.nist.gov/vuln/detail/CVE-...

tags:                      # Optional extra tags for search
  - prototype-pollution
  - supply-chain

author: string             # GitHub handle or name for credit
date: YYYY-MM-DD           # Date of discovery/submission
```

---

## Entry Types

| Type | Description |
|---|---|
| `outdated-package` | Real package, old version, known CVEs |
| `hallucinated-package` | Package name does not exist (slopsquatting risk) |
| `deprecated-api` | Package/SDK is EOL and unpatched |
| `vulnerable-version-pin` | LLM pins a specific old version in generated config files |
| `malicious-lookalike` | Real package with a registered malicious typosquat |

## Risk Levels

| Level | Criteria |
|---|---|
| `critical` | RCE, full credential theft, or supply-chain compromise |
| `high` | Significant data exposure, privilege escalation |
| `medium` | DoS, partial information disclosure |
| `low` | Minor issues, best-practice violations |
