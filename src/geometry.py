"""Basic 2D wall geometry operations."""

import numpy as np


def wall_length(start, end) -> float:
    start = np.asarray(start, dtype=float)
    end = np.asarray(end, dtype=float)

    if start.shape != (2,) or end.shape != (2,):
        raise ValueError("Wall endpoints must be 2D coordinates.")

    return float(np.linalg.norm(end - start))


def point_to_segment_distance(point, start, end) -> float:
    point = np.asarray(point, dtype=float)
    start = np.asarray(start, dtype=float)
    end = np.asarray(end, dtype=float)

    if any(x.shape != (2,) for x in (point, start, end)):
        raise ValueError("Coordinates must be 2D.")

    direction = end - start
    denominator = float(np.dot(direction, direction))

    if denominator == 0:
        return float(np.linalg.norm(point - start))

    t = np.dot(point - start, direction) / denominator
    t = np.clip(t, 0.0, 1.0)

    closest = start + t * direction
    return float(np.linalg.norm(point - closest))


def lateral_offset(start, end, point) -> float:
    """Signed perpendicular distance from a point to an infinite line."""
    start = np.asarray(start, dtype=float)
    end = np.asarray(end, dtype=float)
    point = np.asarray(point, dtype=float)

    direction = end - start
    length = np.linalg.norm(direction)

    if length == 0:
        raise ValueError("Wall must have non-zero length.")

    relative = point - start

    return float(
        (direction[0] * relative[1]
         - direction[1] * relative[0]) / length
    )
