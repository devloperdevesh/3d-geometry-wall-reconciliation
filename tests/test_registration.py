import numpy as np
import pytest

from src.registration import estimate_translation, apply_translation


def test_estimate_translation():
    source = np.array([[0, 0, 0], [1, 0, 0]], dtype=float)
    target = source + np.array([2, 3, 4])

    result = estimate_translation(source, target)

    assert np.allclose(result, [2, 3, 4])


def test_apply_translation():
    points = np.array([[0, 0, 0]], dtype=float)
    result = apply_translation(points, np.array([1, 2, 3]))

    assert np.allclose(result, [[1, 2, 3]])
