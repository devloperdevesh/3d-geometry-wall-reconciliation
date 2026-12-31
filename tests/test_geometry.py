import numpy as np
import pytest

from src.geometry import (
    wall_length,
    point_to_segment_distance,
    lateral_offset,
)


def test_wall_length():
    assert wall_length((0, 0), (3, 4)) == pytest.approx(5.0)


def test_point_to_segment_distance():
    assert point_to_segment_distance(
        (1, 1), (0, 0), (2, 0)
    ) == pytest.approx(1.0)


def test_lateral_offset():
    assert lateral_offset(
        (0, 0), (2, 0), (1, 1)
    ) == pytest.approx(1.0)
