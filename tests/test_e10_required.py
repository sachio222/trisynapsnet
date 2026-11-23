"""E10 eighteenth amendment: the points and lists of the required-plateau run."""

import importlib.util
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("e10_required", REPO / "scripts" / "e10_required.py")
rq = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rq)


def test_points_and_lists():
    rq.configure()
    assert len(rq.POINTS) == 10 and len(set(rq.POINTS)) == 10
    assert list(rq.pl.TEST_SEEDS) == list(range(70, 80))
    assert list(rq.pl.RECALL_SEEDS) == list(range(70, 75))
    assert list(rq.pl.RESET_SEEDS) == [70, 71]
    assert rq.pl.POINTS == rq.POINTS
    assert {s for _, s in rq.POINTS} == {0.36, 0.43}
