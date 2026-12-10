import pytest

from aeb_pd.tracker import Tracker


@pytest.mark.ketryx("TC-005")
def test_track_identity_and_range_rate():
    trk = Tracker(dt=0.05)
    for k in range(20):
        d = 40.0 - 10.0 * 0.05 * k
        tracks = trk.update([(d, 0.2), (d + 1.0, 3.2)])
    assert len(tracks) == 2
    assert {t.track_id for t in tracks} == {1, 2}
    first = next(t for t in tracks if t.track_id == 1)
    assert first.range_rate_mps == pytest.approx(-10.0, abs=0.5)
    assert first.age == 20
