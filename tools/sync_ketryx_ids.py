#!/usr/bin/env python3
"""Build ketryx-id-map.json: Git item ID (e.g. TC-008) -> Ketryx item ID (KXITM...).

Ketryx links automated test results by Ketryx item ID, which only exists after
Ketryx has scanned the repository. Run this once after the first scan (and
again whenever you add test cases), then commit the updated map.

    export KETRYX_URL=https://<your-demo-env>   # defaults to https://app.ketryx.com
    export KETRYX_API_KEY=KXTK_...
    export KETRYX_PROJECT_ID=KXPRJ...
    python tools/sync_ketryx_ids.py

Items are matched by repository item ID when the API returns one, otherwise by
exact title (titles are unique in this repo). If the API shape differs in your
environment, fill ketryx-id-map.json by hand from the item pages in Ketryx.
"""
from __future__ import annotations

import json
import os
import sys
import urllib.request

from itemlib import ROOT, load_items


def fetch_items(url: str, key: str, project: str) -> list[dict]:
    out, start = [], 0
    while True:
        req = urllib.request.Request(
            f"{url}/api/v1/projects/{project}/items?startAt={start}&maxResults=1000",
            headers={"Authorization": f"Bearer {key}", "Accept": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.load(resp)
        batch = data.get("items", data if isinstance(data, list) else [])
        out.extend(batch)
        if len(batch) < 1000:
            return out
        start += 1000


def _leaves(obj, prefix=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from _leaves(v, f"{prefix}.{k}" if prefix else k)
    elif isinstance(obj, list):
        for v in obj:
            yield from _leaves(v, prefix)
    else:
        yield prefix, obj


def main() -> int:
    url = os.environ.get("KETRYX_URL", "https://app.ketryx.com").rstrip("/")
    key, project = os.environ.get("KETRYX_API_KEY"), os.environ.get("KETRYX_PROJECT_ID")
    if not key or not project:
        print("Set KETRYX_API_KEY and KETRYX_PROJECT_ID.", file=sys.stderr)
        return 2
    local = load_items()
    by_title = {it["title"]: iid for iid, it in local.items()}
    mapping: dict[str, str] = {}
    for item in fetch_items(url, key, project):
        kx_id = item.get("id", "")
        git_id = next((v for k, v in _leaves(item) if "repositoryitemid" in k.lower().replace("_", "") and v in local), None)
        git_id = git_id or by_title.get(item.get("title") or item.get("name") or "")
        if git_id and kx_id:
            mapping[git_id] = kx_id
    path = ROOT / "ketryx-id-map.json"
    path.write_text(json.dumps(dict(sorted(mapping.items())), indent=2) + "\n")
    missing = sorted(i for i, it in local.items() if it["type"] == "Test Case" and i not in mapping)
    print(f"Mapped {len(mapping)} items -> {path.name}. Test cases not mapped: {missing or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
