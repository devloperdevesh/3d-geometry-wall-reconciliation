"""Rigid translation estimation utilities."""

import numpy as np


def estimate_translation(
    source: np.ndarray,
    target: np.ndarray
) -> np.ndarray:
    """Estimate translation between corresponding point sets."""
    source = np.asarray(source, dtype=float)
    target = np.asarray(target, dtype=float)

    if source.shape != target.shape:
        raise ValueError("Point sets must have matching shapes.")

    if source.ndim != 2 or source.shape[1] != 3:
        raise ValueError("Point sets must have shape (N, 3).")

    if len(source) == 0:
        raise ValueError("Point sets cannot be empty.")

    return np.median(target - source, axis=0)


def apply_translation(
    points: np.ndarray,
    translation: np.ndarray
) -> np.ndarray:
    """Apply a translation vector to points."""
    points = np.asarray(points, dtype=float)
    translation = np.asarray(translation, dtype=float)

    if translation.shape != (3,):
        raise ValueError("Translation must have shape (3,).")

    return points + translation
