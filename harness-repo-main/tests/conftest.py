"""Shared test configuration.

Every test is marked by the folder it lives in, so `pytest -m "not chaos"` or
`pytest -m contract` select whole folders without decorating each test.
"""

from pathlib import Path

import pytest

TESTS_ROOT = Path(__file__).parent
FOLDER_MARKERS = {"workflow", "replay", "contract", "evals", "chaos"}


def pytest_collection_modifyitems(items: list[pytest.Item]) -> None:
    for item in items:
        folder = Path(item.path).relative_to(TESTS_ROOT).parts[0]
        if folder in FOLDER_MARKERS:
            item.add_marker(getattr(pytest.mark, folder))
