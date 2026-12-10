"""Small helpers to read Ketryx Git-based item Markdown files."""
from __future__ import annotations

import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
ITEMS = ROOT / "items"
FM = re.compile(r"\A---\n(.*?)\n---\n", re.S)
RELATIONS = {
    "itemAffects", "itemContainsTests", "itemFoundAnomaly", "itemFulfills", "itemHasParent", "itemHasRootCause",
    "itemImplements", "itemIntroducesRisk", "itemIsRiskControlledBy", "itemExecutes", "itemRelatesTo",
    "itemIsRelatedTo", "itemResolvedBy", "itemResultsIn", "itemTests", "itemUses", "itemTriggers", "itemIsTriggeredBy",
}


def load_items() -> dict[str, dict]:
    items = {}
    for path in sorted(ITEMS.rglob("*.md")):
        text = path.read_text()
        m = FM.match(text)
        if not m:
            continue
        front = yaml.safe_load(m.group(1))
        title = next((ln[2:].strip() for ln in text[m.end():].splitlines() if ln.startswith("# ")), "")
        rels = {k: [x.strip() for x in str(v).split(",") if x.strip()] for k, v in front.items() if k in RELATIONS}
        items[front["itemId"]] = {"path": path, "type": front["itemType"], "title": title, "front": front, "relations": rels}
    return items
