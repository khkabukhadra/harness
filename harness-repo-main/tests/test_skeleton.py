"""Milestone #1 smoke test: the package installs and every subpackage imports."""

import importlib

import pytest

import harness

SUBPACKAGES = [
    "domain", "workflows", "activities", "crawl", "llm", "limits",
    "store", "blobs", "telemetry", "worker", "api",
]


def test_version_comes_from_installed_metadata() -> None:
    assert harness.__version__ == "0.1.0"


@pytest.mark.parametrize("name", SUBPACKAGES)
def test_subpackage_imports_and_states_its_rule(name: str) -> None:
    module = importlib.import_module(f"harness.{name}")
    assert module.__doc__ is not None
    assert "Rule:" in module.__doc__
