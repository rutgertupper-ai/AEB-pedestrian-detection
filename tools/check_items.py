#!/usr/bin/env python3
"""Local traceability check for the Git-based Ketryx items (runs in CI).

Fails on broken references; reports (without failing) the intentional
traceability gaps that the demo uses to show Ketryx's RTM.
"""
from __future__ import annotations

import sys
from collections import Counter

from itemlib import load_items


def main() -> int:
    items = load_items()
    print("Items:", dict(Counter(i["type"] for i in items.values())))
    broken = [(iid, rel, t) for iid, it in items.items() for rel, ts in it["relations"].items() for t in ts
              if t not in items]
    tested = {t for it in items.values() for t in it["relations"].get("itemTests", [])}
    fulfilled = {t for it in items.values() for t in it["relations"].get("itemFulfills", [])}
    controlled = {iid for iid, it in items.items() if it["relations"].get("itemIsRiskControlledBy")}
    leaf_rq = [i for i, it in items.items() if it["type"] == "Requirement" and not i.startswith("RQ-SG")]
    gaps = {
        "Requirements without a test": [i for i in leaf_rq if i not in tested],
        "Requirements without a software spec": [i for i in leaf_rq if i not in fulfilled],
        "Software specs without a test": [i for i, it in items.items() if it["type"] == "Software Item Spec" and i not in tested],
        "Risks without a risk control": [i for i, it in items.items() if it["type"] == "Risk" and i not in controlled],
    }
    for name, ids in gaps.items():
        print(f"{name}: {', '.join(ids) or 'none'}")
    if broken:
        print("BROKEN REFERENCES:", broken)
        return 1
    print("All references resolve.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
