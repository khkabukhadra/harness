# lead-enrichment-harness

Durable AI lead enrichment. Temporal orchestrates, Crawl4AI fetches and prunes pages,
Instructor and Pydantic turn them into typed leads, and OpenTelemetry with Langfuse
show what happened and what it cost. Built milestone by milestone from the coding
milestones workbook.

## Set up

Requires uv; it installs Python 3.12 itself.

    uv sync
    uv run pytest

## Layout

- `src/harness/`: one package per concern. Each `__init__.py` states the rule that package keeps.
- `tests/`: unit, workflow, replay, contract, evals and chaos. Each folder's README says when it runs.

## Changes

`main` is protected: every change arrives through a pull request.
Required approvals: 0 while one developer works the plan; raise to 1 when a second reviewer joins.
