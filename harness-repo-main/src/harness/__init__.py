"""Lead enrichment harness: durable AI lead enrichment on Temporal.

Package map (each subpackage states its own rule in its docstring):
domain, workflows, activities, crawl, llm, limits, store, blobs, telemetry, worker, api.
"""

from importlib.metadata import version

__version__ = version("lead-enrichment-harness")
__all__ = ["__version__"]


