"""Confidence utilities."""

import numpy as np


def evidence_confidence(
    coverage: float,
    normal_consistency: float,
    residual_quality: float
) -> float:
    """Combine bounded evidence indicators into a confidence score."""
    values = np.asarray(
        [coverage, normal_consistency, residual_quality],
        dtype=float
    )

    if not np.isfinite(values).all():
        raise ValueError("Confidence inputs must be finite.")

    if np.any((values < 0) | (values > 1)):
        raise ValueError("Confidence inputs must be between 0 and 1.")

    return float(np.mean(values))
