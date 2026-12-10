#!/usr/bin/env python3
"""Rewrite severity / likelihood values in items/risks/*.md to match the risk
configuration of your Ketryx project.

Git-based risks are read-only in Ketryx and their select-field values must
match the options defined in the project's risk configuration. The files ship
with the Ketryx demo 3-level scale (Low / Medium / High). If your demo project uses different labels, edit
the MAPPING below (left: value in the files, right: label in Ketryx) and run:

    python tools/remap_risk_values.py
"""
from __future__ import annotations

import re

from itemlib import ITEMS

SEVERITY_FIELDS = ("Initial severity", "Residual severity")
LIKELIHOOD_FIELDS = (
    "Initial likelihood of occurrence (P1)", "Initial likelihood of harm (P2)",
    "Residual likelihood of occurrence (P1)", "Residual likelihood of harm (P2)",
)

MAPPING = {
    "Low": "Low",
    "Medium": "Medium",
    "High": "High",
}


def main() -> None:
    fields = SEVERITY_FIELDS + LIKELIHOOD_FIELDS
    pattern = re.compile(rf"^({'|'.join(re.escape(f) for f in fields)}): (.+)$", re.M)
    changed = 0
    for path in sorted((ITEMS / "risks").glob("*.md")):
        text = path.read_text()
        new = pattern.sub(lambda m: f"{m.group(1)}: {MAPPING.get(m.group(2).strip(), m.group(2).strip())}", text)
        if new != text:
            path.write_text(new)
            changed += 1
    print(f"Updated {changed} risk files.")


if __name__ == "__main__":
    main()
