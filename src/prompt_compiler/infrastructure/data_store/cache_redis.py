"""Data Store: Cache (Redis) Adapter."""

from __future__ import annotations

from typing import Any


class RedisCacheAdapter:
    """In-memory Redis caching adapter for fast prompt lookup."""

    def __init__(self) -> None:
        self._cache: dict[str, Any] = {}

    def get(self, key: str) -> Any | None:
        return self._cache.get(key)

    def set(self, key: str, value: Any, ttl_seconds: int = 3600) -> None:
        self._cache[key] = value
