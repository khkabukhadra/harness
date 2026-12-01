"""Logging, OpenTelemetry, Langfuse and masking setup.

Rule: Langfuse runs on its own TracerProvider; secrets and unmasked personal data never leave.
"""
