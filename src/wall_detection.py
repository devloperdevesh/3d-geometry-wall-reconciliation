"""Wall candidate data structures."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Wall:
    wall_id: str
    start: tuple[float, float]
    end: tuple[float, float]
    thickness: float

    def __post_init__(self):
        if not self.wall_id:
            raise ValueError("wall_id cannot be empty.")

        if self.thickness <= 0:
            raise ValueError("Wall thickness must be positive.")

        if self.start == self.end:
            raise ValueError("Wall endpoints must differ.")
