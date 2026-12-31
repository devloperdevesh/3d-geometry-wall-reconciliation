import pytest

from src.wall_detection import Wall
from src.reconciliation import ReconciliationResult


def test_wall_creation():
    wall = Wall("w1", (0, 0), (3, 0), 0.1)
    assert wall.wall_id == "w1"


def test_wall_rejects_zero_thickness():
    with pytest.raises(ValueError):
        Wall("w1", (0, 0), (3, 0), 0)


def test_result_rejects_unknown_operation():
    result = ReconciliationResult(edits=[{"op": "unknown"}])

    with pytest.raises(ValueError):
        result.validate()
