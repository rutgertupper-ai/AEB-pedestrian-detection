import json
import shutil
from pathlib import Path

import pytest

from aeb_pd.integrity import IntegrityError, verify_model

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / "models" / "pd_net_v1.0.0.weights"
MANIFEST = json.loads((ROOT / "models" / "model_manifest.json").read_text())
KEY = b"demo-signing-key-not-a-secret"


@pytest.mark.ketryx("TC-013")
def test_released_model_verifies():
    verify_model(MODEL, MANIFEST, KEY)


@pytest.mark.ketryx("TC-013")
def test_tampered_weights_rejected(tmp_path):
    bad = tmp_path / "w.weights"
    shutil.copy(MODEL, bad)
    data = bytearray(bad.read_bytes())
    data[100] ^= 0xFF
    bad.write_bytes(bytes(data))
    with pytest.raises(IntegrityError, match="hash"):
        verify_model(bad, MANIFEST, KEY)


@pytest.mark.ketryx("TC-013")
def test_unsigned_manifest_change_rejected():
    altered = dict(MANIFEST, score_threshold=0.05)
    with pytest.raises(IntegrityError, match="signature"):
        verify_model(MODEL, altered, KEY)
