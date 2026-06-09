from __future__ import annotations

import json
import os
import time
from pathlib import Path
from collections import OrderedDict
from typing import Optional

from config import SNAPSHOT_DIR, CACHE_TTL


class LRUCache:
    """Simple LRU cache with TTL support."""

    def __init__(self, maxsize: int = 500, ttl: int = 3600):
        self.maxsize = maxsize
        self.ttl = ttl
        self._store: OrderedDict[str, tuple[float, dict]] = OrderedDict()

    def get(self, key: str) -> Optional[dict]:
        if key not in self._store:
            return None
        ts, value = self._store[key]
        if time.time() - ts > self.ttl:
            del self._store[key]
            return None
        self._store.move_to_end(key)
        return value

    def set(self, key: str, value: dict) -> None:
        if key in self._store:
            self._store.move_to_end(key)
        self._store[key] = (time.time(), value)
        while len(self._store) > self.maxsize:
            self._store.popitem(last=False)

    def keys(self) -> list[str]:
        return list(self._store.keys())

    def clear(self) -> None:
        self._store.clear()

    def stats(self) -> dict:
        total = len(self._store)
        expired = sum(1 for _, (ts, _) in self._store.items() if time.time() - ts > self.ttl)
        return {"total": total, "expired": expired, "fresh": total - expired}


class SnapshotStore:
    """JSON file-based persistent cache."""

    def __init__(self, snapshot_dir: str = SNAPSHOT_DIR):
        self.dir = Path(snapshot_dir)
        self.dir.mkdir(parents=True, exist_ok=True)

    def _path(self, key: str) -> Path:
        safe = key.replace("/", "_").replace("\\", "_")
        return self.dir / f"{safe}.json"

    def read(self, key: str) -> Optional[dict]:
        path = self._path(key)
        if not path.exists():
            return None
        try:
            with open(path, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            return None

    def write(self, key: str, data: dict) -> None:
        path = self._path(key)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2, default=str)

    def list_recent(self, days: int = 7) -> list[str]:
        cutoff = time.time() - days * 86400
        result = []
        for p in self.dir.glob("*.json"):
            if p.stat().st_mtime > cutoff:
                result.append(p.stem)
        return result

    def load_all_recent(self) -> dict[str, dict]:
        data = {}
        for key in self.list_recent():
            d = self.read(key)
            if d:
                data[key] = d
        return data

    def write_versioned(self, key: str, data: dict) -> None:
        """Write latest snapshot AND a dated copy for change tracking history."""
        self.write(key, data)
        from datetime import datetime
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        versioned_path = self._path(f"{key}_{ts}")
        with open(versioned_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2, default=str)
        self._prune_versions(key, max_keep=48)

    def _prune_versions(self, base_key: str, max_keep: int = 48) -> None:
        """Remove oldest versioned snapshots, keeping only max_keep."""
        safe = base_key.replace("/", "_").replace("\\", "_")
        matching = sorted(self.dir.glob(f"{safe}_20*.json"))
        while len(matching) > max_keep:
            oldest = matching.pop(0)
            oldest.unlink()


class CacheManager:
    """Dual-layer cache: L1 (in-memory LRU) + L2 (JSON snapshots)."""

    def __init__(self, maxsize: int = 500, ttl: int = CACHE_TTL):
        self.l1 = LRUCache(maxsize=maxsize, ttl=ttl)
        self.l2 = SnapshotStore()

    def get(self, key: str) -> Optional[dict]:
        data = self.l1.get(key)
        if data is not None:
            return data
        data = self.l2.read(key)
        if data is not None:
            self.l1.set(key, data)
        return data

    def set(self, key: str, data: dict) -> None:
        self.l1.set(key, data)
        self.l2.write(key, data)

    def set_versioned(self, key: str, data: dict) -> None:
        """Write to L1 + versioned L2 (keeps history for change tracking)."""
        self.l1.set(key, data)
        self.l2.write_versioned(key, data)

    def warmup(self) -> int:
        count = 0
        for key, data in self.l2.load_all_recent().items():
            self.l1.set(key, data)
            count += 1
        return count

    @property
    def stats(self) -> dict:
        return {"l1": self.l1.stats(), "snapshot_count": len(os.listdir(SNAPSHOT_DIR))}
