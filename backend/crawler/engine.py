from __future__ import annotations

import asyncio
import logging
from typing import AsyncIterator, Optional

from scrapling.fetchers import Fetcher, StealthyFetcher
from crawler.parsers import (
    parse_transfermarkt_player,
    parse_fbref_player,
    parse_wikipedia_player,
    PlayerParseResult,
)
from cache.store import CacheManager
from config import CRAWL_DELAY, CRAWL_MAX_CONCURRENT

logger = logging.getLogger(__name__)


class SpiderEngine:
    def __init__(self, cache: CacheManager):
        self.cache = cache
        self.semaphore = asyncio.Semaphore(CRAWL_MAX_CONCURRENT)
        self.fetcher = Fetcher()
        self._stealth = None

    @property
    def stealth(self):
        if self._stealth is None:
            self._stealth = StealthyFetcher()
        return self._stealth

    def _cache_key(self, source: str, name: str, season: int) -> str:
        return f"{source}_player_{name.lower().strip()}_{season}"

    async def _fetch_source(
        self, source: str, name: str, season: int
    ) -> PlayerParseResult:
        async with self.semaphore:
            await asyncio.sleep(CRAWL_DELAY)

            loop = asyncio.get_running_loop()

            match source:
                case "transfermarkt":
                    result = await loop.run_in_executor(
                        None, parse_transfermarkt_player, self.stealth, name, season
                    )
                case "fbref":
                    result = await loop.run_in_executor(
                        None, parse_fbref_player, self.stealth, name, season
                    )
                case "wikipedia":
                    result = await loop.run_in_executor(
                        None, parse_wikipedia_player, self.fetcher, name, season
                    )
                case _:
                    result = PlayerParseResult(source=source, name=name, success=False, error=f"Unknown source: {source}")

            if result.success and result.data:
                key = self._cache_key(source, name, season)
                self.cache.set(key, result.data)

            return result

    async def fetch_player_stream(
        self, name: str, sources: Optional[list[str]] = None, season: int = 2022
    ) -> AsyncIterator[dict]:
        if sources is None:
            sources = ["transfermarkt", "fbref", "wikipedia"]

        tasks = []
        for source in sources:
            key = self._cache_key(source, name, season)
            cached = self.cache.get(key)
            if cached:
                yield {
                    "event": "partial_data",
                    "source": source,
                    "player": name,
                    "from_cache": True,
                    "data": cached,
                }
            else:
                tasks.append(self._fetch_source(source, name, season))

        if not tasks:
            logger.info(f"All data for '{name}' served from cache")
            return

        for coro in asyncio.as_completed(tasks):
            result = await coro
            yield {
                "event": "partial_data",
                "source": result.source,
                "player": result.name,
                "from_cache": False,
                "data": result.data if result.success else None,
                "error": result.error if not result.success else None,
            }

    async def fetch_multiple_players(
        self, names: list[str], sources: Optional[list[str]] = None, season: int = 2022
    ) -> AsyncIterator[dict]:
        all_sources = sources or ["transfermarkt", "fbref", "wikipedia"]
        total = len(names) * len(all_sources)
        completed = 0

        for name in names:
            async for event in self.fetch_player_stream(name, sources, season):
                completed += 1
                yield {
                    **event,
                    "progress": f"{completed}/{total}",
                    "step": "crawling",
                }
