"""Evaluation helpers."""

import json
from pathlib import Path


def load_json(path: str | Path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def compare_with_reference(prediction, reference):
    """Return a basic exact comparison; not the official geometry score."""
    return prediction == reference
