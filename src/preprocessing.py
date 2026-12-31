"""Input validation and point-cloud preprocessing."""

from pathlib import Path
import numpy as np


def validate_points(points: np.ndarray) -> np.ndarray:
    """Validate an Nx3 point array and discard non-finite rows."""
    points = np.asarray(points, dtype=float)

    if points.ndim != 2 or points.shape[1] != 3:
        raise ValueError("Points must have shape (N, 3).")

    return points[np.isfinite(points).all(axis=1)]


def load_ply(path: str | Path) -> np.ndarray:
    """Load XYZ coordinates from a PLY file using trimesh."""
    import trimesh

    cloud = trimesh.load(str(path), process=False)

    if not hasattr(cloud, "vertices"):
        raise ValueError("PLY file does not contain point vertices.")

    return validate_points(np.asarray(cloud.vertices))


def voxel_downsample(
    points: np.ndarray,
    voxel_size: float
) -> np.ndarray:
    """Downsample points using a simple voxel-grid centroid."""
    points = validate_points(points)

    if voxel_size <= 0:
        raise ValueError("voxel_size must be positive.")

    voxel_indices = np.floor(points / voxel_size).astype(np.int64)
    _, inverse = np.unique(
        voxel_indices,
        axis=0,
        return_inverse=True
    )

    sums = np.zeros((inverse.max() + 1, 3), dtype=float)
    counts = np.bincount(inverse)

    np.add.at(sums, inverse, points)

    return sums / counts[:, None]
