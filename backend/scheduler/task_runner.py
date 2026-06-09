"""Lightweight asyncio-based scheduler for periodic data refresh.
All persistence goes through the existing CacheManager snapshot mechanism.
No external dependencies — just asyncio + the app's own cache/store layers.
"""

from __future__ import annotations

import asyncio
import logging
import time
from typing import Callable, Awaitable

from cache.store import CacheManager

logger = logging.getLogger(__name__)


class SnapshotScheduler:
    """Registers named tasks and runs them on a background asyncio loop.

    Each task writes its output via cache.set(key, data), which persists
    to both L1 (LRU) and L2 (JSON snapshot under backend/snapshots/).
    Snapshot keys are prefixed ``scheduled_<task_name>`` so they are
    distinguishable from ad-hoc API snapshots.
    """

    def __init__(self, cache: CacheManager):
        self.cache = cache
        self._tasks: dict[str, dict] = {}  # name -> {interval, fn, last_run, next_run, status}
        self._running = False
        self._task_handle: asyncio.Task | None = None
        self._log: list[dict] = []  # last 50 execution records

    # ------------------------------------------------------------------
    # Registration
    # ------------------------------------------------------------------

    def register(self, name: str, interval_s: int, fn: Callable[[], Awaitable[dict]]):
        """Register a periodic task.

        Args:
            name: Unique task name (snapshot key becomes ``scheduled_<name>``).
            interval_s: Minimum seconds between runs.
            fn: Async callable that returns a dict to persist.
        """
        self._tasks[name] = {
            "interval_s": interval_s,
            "fn": fn,
            "last_run": None,
            "next_run": time.time(),  # run immediately on start
            "status": "pending",
        }
        logger.info(f"Scheduler registered: {name} (every {interval_s}s)")

    # ------------------------------------------------------------------
    # Lifecycle
    # ------------------------------------------------------------------

    async def start(self):
        """Launch the background loop. Called from FastAPI startup."""
        if self._running:
            return
        self._running = True
        self._task_handle = asyncio.create_task(self._loop())
        logger.info(f"Scheduler started with {len(self._tasks)} tasks")

    async def stop(self):
        """Stop the background loop. Called from FastAPI shutdown."""
        self._running = False
        if self._task_handle:
            self._task_handle.cancel()
            try:
                await self._task_handle
            except asyncio.CancelledError:
                pass
        logger.info("Scheduler stopped")

    # ------------------------------------------------------------------
    # Manual trigger
    # ------------------------------------------------------------------

    async def run_once(self, name: str) -> dict:
        """Manually trigger a task and return its result."""
        task = self._tasks.get(name)
        if not task:
            raise KeyError(f"Unknown task: {name}")
        return await self._execute(name, task)

    # ------------------------------------------------------------------
    # Status
    # ------------------------------------------------------------------

    @property
    def status(self) -> dict:
        """Return status of all registered tasks."""
        tasks = {}
        for name, t in self._tasks.items():
            tasks[name] = {
                "interval_s": t["interval_s"],
                "last_run": t["last_run"],
                "next_run": t["next_run"],
                "status": t["status"],
            }
        return {"tasks": tasks, "log": self._log[-20:]}

    # ------------------------------------------------------------------
    # Internals
    # ------------------------------------------------------------------

    async def _loop(self):
        """Main scheduling loop — runs until stopped."""
        while self._running:
            now = time.time()
            for name, task in list(self._tasks.items()):
                if now >= task["next_run"]:
                    asyncio.create_task(self._execute(name, task))
                    task["next_run"] = now + task["interval_s"]
            await asyncio.sleep(15)  # check every 15s

    async def _execute(self, name: str, task: dict) -> dict:
        """Run a single task, persist result, and log outcome."""
        task["status"] = "running"
        started = time.time()
        snapshot_key = f"scheduled_{name}"
        # Read old snapshot before overwriting (for delta computation)
        old_data = self.cache.get(snapshot_key)
        try:
            data = await task["fn"]()
            if not isinstance(data, dict):
                data = {"result": data}
            data["_snapshot_ts"] = time.time()
            data["_snapshot_source"] = "scheduler"
            # Versioned write for trackable tasks
            if name in ("news", "player_values", "sentiment"):
                self.cache.set_versioned(snapshot_key, data)
                self._compute_and_store_deltas(name, old_data, data)
            else:
                self.cache.set(snapshot_key, data)
            task["status"] = "ok"
            task["last_run"] = time.time()
            elapsed = time.time() - started
            self._add_log(name, "ok", elapsed)
            logger.info(f"Scheduler [{name}] done in {elapsed:.1f}s")
            return data
        except Exception as exc:
            task["status"] = "error"
            task["last_run"] = time.time()
            elapsed = time.time() - started
            self._add_log(name, f"error: {exc}", elapsed)
            logger.error(f"Scheduler [{name}] failed: {exc}")
            return {"error": str(exc)}

    def _compute_and_store_deltas(self, task_name: str, old: dict | None, new: dict) -> None:
        """Compare old and new snapshots, store meaningful changes."""
        if not old:
            return
        deltas = self.cache.get("scheduled_deltas") or {"changes": [], "updated_at": None}
        changes = list(deltas.get("changes", []))

        if task_name == "player_values":
            old_players = old.get("players", {})
            new_players = new.get("players", {})
            for name, np in new_players.items():
                op = old_players.get(name, {})
                old_val = self._extract_value(op)
                new_val = self._extract_value(np)
                if old_val and new_val and old_val != new_val:
                    changes.append({
                        "type": "player_value",
                        "name": name,
                        "old": old_val,
                        "new": new_val,
                        "ts": time.time(),
                    })

        if task_name == "sentiment":
            old_s = old.get("sentiment", {})
            new_s = new.get("sentiment", {})
            if old_s.get("positive_pct") != new_s.get("positive_pct"):
                changes.append({
                    "type": "sentiment",
                    "old_positive": old_s.get("positive_pct"),
                    "new_positive": new_s.get("positive_pct"),
                    "ts": time.time(),
                })

        if task_name == "news":
            old_count = len(old.get("articles", old.get("result", [])))
            new_count = len(new.get("articles", new.get("result", [])))
            if new_count != old_count:
                changes.append({
                    "type": "news_count",
                    "old": old_count,
                    "new": new_count,
                    "ts": time.time(),
                })

        deltas["changes"] = changes[-20:]  # keep last 20 changes
        deltas["updated_at"] = time.time()
        self.cache.set("scheduled_deltas", deltas)

    @staticmethod
    def _extract_value(player_data: dict) -> str:
        """Extract market value string from player profile."""
        if not player_data:
            return ""
        tm = player_data.get("transfermarkt", {})
        if isinstance(tm, dict):
            return tm.get("market_value", tm.get("value", ""))
        return ""

    def _add_log(self, task: str, status: str, elapsed: float):
        self._log.append({"task": task, "status": status, "elapsed": round(elapsed, 2), "ts": time.time()})
        if len(self._log) > 50:
            self._log = self._log[-50:]
