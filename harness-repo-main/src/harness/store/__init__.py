"""Lead store repository and migrations (PostgreSQL).

Rule: writes only through an UPSERT on an explicit idempotency key.
"""
