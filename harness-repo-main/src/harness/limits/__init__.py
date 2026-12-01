"""Shared rate limiter on Redis: token bucket per domain, sliding window per provider.

Rule: every outbound request acquires a token here first.
"""
