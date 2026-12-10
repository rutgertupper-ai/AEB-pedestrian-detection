"""Links pytest tests to Ketryx items.

Each test carries ``@pytest.mark.ketryx("TC-008")`` with the Git item ID of the
Test Case it automates. Ketryx links automated results by *Ketryx* item ID
(KXITM...), not by Git item ID, so this hook looks the ID up in
``ketryx-id-map.json`` (filled by ``tools/sync_ketryx_ids.py`` after the first
Ketryx scan) and writes it to the JUnit ``tested-item-id`` property.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

_ID_MAP_PATH = ROOT / "ketryx-id-map.json"
_ID_MAP: dict[str, str] = json.loads(_ID_MAP_PATH.read_text()) if _ID_MAP_PATH.exists() else {}


def pytest_configure(config: pytest.Config) -> None:
    config.addinivalue_line("markers", "ketryx(*item_ids): Git item IDs of the Ketryx Test Cases this test automates")


@pytest.fixture(autouse=True)
def _ketryx_trace(request: pytest.FixtureRequest, record_property) -> None:
    marker = request.node.get_closest_marker("ketryx")
    if marker is None:
        return
    git_ids = list(marker.args)
    record_property("git-item-id", ", ".join(git_ids))
    ketryx_ids = [_ID_MAP[g] for g in git_ids if g in _ID_MAP]
    if ketryx_ids:
        record_property("tested-item-id", ", ".join(ketryx_ids))
