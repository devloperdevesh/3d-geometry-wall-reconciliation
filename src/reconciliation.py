"""Initial reconciliation result structures."""

from dataclasses import dataclass, field
from typing import Any


VALID_OPERATIONS = {
    "move_wall",
    "delete_wall",
    "add_wall"
}


@dataclass
class ReconciliationResult:
    edits: list[dict[str, Any]] = field(default_factory=list)
    insufficient_evidence: list[dict[str, str]] = field(
        default_factory=list
    )

    def validate(self):
        for edit in self.edits:
            if edit.get("op") not in VALID_OPERATIONS:
                raise ValueError(
                    f"Unsupported operation: {edit.get('op')}"
                )

        return self


def reconcile(model: dict, scan_points):
    """Placeholder pending implementation against the official brief."""
    raise NotImplementedError(
        "Reconciliation algorithm must be implemented and evaluated "
        "against the official practice cases."
    )
