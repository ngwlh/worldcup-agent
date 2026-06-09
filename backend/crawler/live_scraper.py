"""
Real-time scraping engine for 2026 World Cup data.
Sources: Wikipedia API, Google News RSS, Transfermarkt (via Scrapling StealthyFetcher)
"""

from __future__ import annotations

import asyncio
import json
import logging
import re
import time
from datetime import datetime
from pathlib import Path
from typing import Any, Optional
from urllib.parse import quote

from scrapling.fetchers import Fetcher  # type: ignore

from cache.store import CacheManager
from .seed_2026 import SEED_NEWS_2026

logger = logging.getLogger(__name__)

# ---- Wikipedia API ----
WIKI_API = "https://en.wikipedia.org/w/api.php"

# ---- News RSS (Bing primary, works in China) ----
NEWS_SOURCES = [
    "https://www.bing.com/news/search?q={query}&format=rss&mkt=zh-CN",
    "https://news.google.com/rss/search?q={query}&hl=zh-CN&gl=CN&ceid=CN:zh-Hans",
]


class LiveScraper:
    """Real scraping engine for World Cup data."""

    def __init__(self, cache: CacheManager):
        self.cache = cache
        self.fetcher = Fetcher()
        self._last_request = 0.0
        self._executor = None  # lazy thread pool

    async def _fetch_async(self, url: str, timeout: int = 10) -> Any:
        """Run blocking Fetcher.get() in thread pool so it doesn't block the event loop."""
        if self._executor is None:
            import concurrent.futures
            self._executor = concurrent.futures.ThreadPoolExecutor(max_workers=3)

        loop = asyncio.get_running_loop()

        def _do_fetch():
            return self.fetcher.get(url)

        try:
            return await asyncio.wait_for(
                loop.run_in_executor(self._executor, _do_fetch),
                timeout=timeout + 5,
            )
        except asyncio.TimeoutError:
            raise RuntimeError(f"Request timed out after {timeout + 5}s: {url}")
        except Exception:
            raise

    async def _rate_limit(self, delay: float = 2.0):
        """Ensure we don't hammer servers."""
        elapsed = time.time() - self._last_request
        if elapsed < delay:
            await asyncio.sleep(delay - elapsed)
        self._last_request = time.time()

    # ================================================
    # Wikipedia API — tournament history & player data
    # ================================================

    async def wiki_search(self, query: str, limit: int = 5) -> list[dict]:
        """Search Wikipedia for World Cup related articles."""
        cache_key = f"wiki_search_{query}_{limit}"
        cached = self.cache.get(cache_key)
        if cached:
            return cached

        await self._rate_limit(1.0)
        params = {
            "action": "query",
            "list": "search",
            "srsearch": query,
            "format": "json",
            "srlimit": limit,
        }
        qs = "&".join(f"{k}={quote(str(v))}" for k, v in params.items())
        url = f"{WIKI_API}?{qs}"

        try:
            resp = await self._fetch_async(url)
            data = resp.json
            results = data.get("query", {}).get("search", [])
            self.cache.set(cache_key, results)
            return results
        except Exception as e:
            logger.warning(f"Wiki search failed: {e}")
            return []

    async def wiki_page_extract(self, title: str, sentences: int = 10) -> str:
        """Get the intro text of a Wikipedia page."""
        cache_key = f"wiki_extract_{title}"
        cached = self.cache.get(cache_key)
        if cached:
            return cached.get("text", "")

        await self._rate_limit(1.0)
        params = {
            "action": "query",
            "format": "json",
            "titles": title,
            "prop": "extracts",
            "exintro": "1",
            "explaintext": "1",
            "exsentences": str(sentences),
        }
        qs = "&".join(f"{k}={quote(str(v))}" for k, v in params.items())
        url = f"{WIKI_API}?{qs}"

        try:
            resp = await self._fetch_async(url)
            data = resp.json
            pages = data.get("query", {}).get("pages", {})
            for _, page in pages.items():
                result = {"title": page.get("title", ""), "text": page.get("extract", "")}
                self.cache.set(cache_key, result)
                return result["text"]
        except Exception as e:
            logger.warning(f"Wiki extract failed for '{title}': {e}")
        return ""

    async def wiki_worldcup_summary(self, year: int = 2022) -> dict:
        """Get comprehensive World Cup tournament summary from Wikipedia."""
        cache_key = f"wc_summary_{year}"
        cached = self.cache.get(cache_key)
        if cached:
            return cached

        title = f"{year}_FIFA_World_Cup"
        await self._rate_limit(1.0)
        params = {
            "action": "query",
            "format": "json",
            "titles": title,
            "prop": "extracts|info|pageimages",
            "exintro": "0",
            "explaintext": "1",
            "inprop": "url",
            "piprop": "thumbnail",
            "pithumbsize": "300",
        }
        qs = "&".join(f"{k}={quote(str(v))}" for k, v in params.items())
        url = f"{WIKI_API}?{qs}"

        try:
            resp = await self._fetch_async(url)
            data = resp.json
            pages = data.get("query", {}).get("pages", {})
            for _, page in pages.items():
                result = {
                    "title": page.get("title", ""),
                    "extract": page.get("extract", "")[:3000],
                    "url": page.get("fullurl", ""),
                    "thumbnail": page.get("thumbnail", {}).get("source", ""),
                }
                self.cache.set(cache_key, result)
                return result
        except Exception as e:
            logger.warning(f"Wiki WC summary failed: {e}")
        return {}

    async def wiki_player_stats(self, player_name: str) -> dict:
        """Get player bio and stats from Wikipedia."""
        cache_key = f"wiki_player_{player_name}"
        cached = self.cache.get(cache_key)
        if cached:
            return cached

        text = await self.wiki_page_extract(player_name, sentences=5)
        result = {"name": player_name, "summary": text, "source": "Wikipedia"}
        self.cache.set(cache_key, result)
        return result

    async def wiki_team_history(self, team_name: str) -> dict:
        """Get national team World Cup history from Wikipedia."""
        cache_key = f"wiki_team_{team_name}"
        cached = self.cache.get(cache_key)
        if cached:
            return cached

        title = f"{team_name}_national_football_team"
        text = await self.wiki_page_extract(title, sentences=8)
        result = {
            "team": team_name,
            "summary": text,
            "source": "Wikipedia",
        }
        self.cache.set(cache_key, result)
        return result

    # ================================================
    # Google News — media monitoring
    # ================================================

    async def fetch_news(self, topic: str = "2026 World Cup", lang: str = "zh-CN", limit: int = 20) -> list[dict]:
        """Fetch latest news — tries Bing News first (works in China), falls back to Google.
        When external sources fail, falls back to seed data without retry storms."""
        cache_key = f"news_{topic}_{lang}"
        cached = self.cache.get(cache_key)
        if cached and time.time() - cached.get("_ts", 0) < 1800:
            return cached.get("articles", [])

        await self._rate_limit(2.0)
        query = quote(f"2026 World Cup {topic}")

        articles = []
        for source_url in NEWS_SOURCES:
            url = source_url.format(query=query)
            try:
                resp = await self._fetch_async(url)
                articles = self._parse_rss(resp.text)[:limit]
                if articles:
                    logger.info(f"News fetched from {source_url.split('/')[2]}: {len(articles)} articles")
                    break
            except Exception:
                continue

        if not articles:
            logger.info("All news sources unreachable — using seed data")
            articles = SEED_NEWS_2026

        result = {"_ts": time.time(), "articles": articles, "source": "rss"}
        self.cache.set(cache_key, result)
        return articles

    def _parse_rss(self, xml_text: str) -> list[dict]:
        """Simple RSS parser — extracts title, link, source, pubDate."""
        articles = []
        # Parse items using regex (avoids XML dependency)
        items = re.findall(r'<item>(.*?)</item>', xml_text, re.DOTALL)
        for item in items:
            title = self._rss_tag(item, 'title')
            link = self._rss_tag(item, 'link')
            source = self._rss_tag(item, 'source')
            pub_date = self._rss_tag(item, 'pubDate')
            desc = self._rss_tag(item, 'description')

            if title and link:
                articles.append({
                    "title": self._clean_html(title),
                    "link": link,
                    "source": source or "Google News",
                    "date": pub_date,
                    "snippet": self._clean_html(desc or "")[:200],
                })
        return articles

    @staticmethod
    def _rss_tag(text: str, tag: str) -> str:
        m = re.search(f'<{tag}[^>]*>(.*?)</{tag}>', text, re.DOTALL)
        return m.group(1).strip() if m else ""

    @staticmethod
    def _clean_html(text: str) -> str:
        return re.sub(r'<[^>]+>', '', text).replace('&amp;', '&').replace('&lt;', '<').replace('&gt;', '>').replace('&quot;', '"')

    # ================================================
    # Transfermarkt — market values (via StealthyFetcher)
    # ================================================

    async def transfermarkt_player_value(self, player_name: str) -> dict:
        """Get player market value from Transfermarkt search API."""
        cache_key = f"tm_value_{player_name}"
        cached = self.cache.get(cache_key)
        if cached:
            return cached

        await self._rate_limit(3.0)

        try:
            search_url = f"https://www.transfermarkt.com/schnellsuche/elitespieler?query={quote(player_name)}&ajax=1"
            resp = await self._fetch_async(search_url)

            if hasattr(resp, 'json'):
                data = resp.json
                if isinstance(data, list) and data:
                    player = data[0]
                    result = {
                        "name": player.get("name", player_name),
                        "market_value": player.get("marketValue", ""),
                        "age": player.get("age"),
                        "position": player.get("position", ""),
                        "club": player.get("club", ""),
                        "nationality": player.get("nationality", ""),
                        "source": "Transfermarkt",
                    }
                    self.cache.set(cache_key, result)
                    return result
        except Exception as e:
            logger.warning(f"Transfermarkt lookup failed for '{player_name}': {e}")

        return {"name": player_name, "error": "Could not fetch", "source": "Transfermarkt"}

    # ================================================
    # Composite: build a full player profile
    # ================================================

    async def get_player_profile(self, player_name: str) -> dict:
        """Build comprehensive player profile from multiple sources."""
        wiki_data, tm_data = await asyncio.gather(
            self.wiki_player_stats(player_name),
            self.transfermarkt_player_value(player_name),
            return_exceptions=True,
        )

        profile = {
            "name": player_name,
            "wikipedia": wiki_data if not isinstance(wiki_data, Exception) else {"error": str(wiki_data)},
            "transfermarkt": tm_data if not isinstance(tm_data, Exception) else {"error": str(tm_data)},
            "fetched_at": datetime.now().isoformat(),
        }
        return profile

    # ================================================
    # Media sentiment / public opinion stats
    # ================================================

    async def get_media_sentiment(self, topic: str = "2026 World Cup") -> dict:
        """Analyze recent news sentiment for a topic."""
        articles = await self.fetch_news(topic, limit=30)

        # Simple keyword-based sentiment (Chinese + English)
        positive_words = ["冠军", "精彩", "伟大", "传奇", "天才", "amazing", "great", "legend", "best", "win", "冠军热门"]
        negative_words = ["受伤", "争议", "问题", "危机", "injury", "controversy", "problem", "crisis", "loss", "失败"]
        neutral_words = ["准备", "训练", "名单", "赛程", "schedule", "training", "squad", "match"]

        pos_count = neg_count = neu_count = 0
        for a in articles:
            text = (a.get("title", "") + " " + a.get("snippet", "")).lower()
            pos = sum(1 for w in positive_words if w.lower() in text)
            neg = sum(1 for w in negative_words if w.lower() in text)
            if pos > neg:
                pos_count += 1
            elif neg > pos:
                neg_count += 1
            else:
                neu_count += 1

        total = max(pos_count + neg_count + neu_count, 1)
        return {
            "topic": topic,
            "total_articles": len(articles),
            "sentiment": {
                "positive_pct": round(pos_count / total * 100),
                "neutral_pct": round(neu_count / total * 100),
                "negative_pct": round(neg_count / total * 100),
            },
            "top_headlines": articles[:5],
            "trending_topics": self._extract_trending(articles),
            "fetched_at": datetime.now().isoformat(),
        }

    def _extract_trending(self, articles: list[dict], top_n: int = 8) -> list[str]:
        """Extract trending entity names from news headlines."""
        # Very simple frequency-based extraction
        from collections import Counter
        words = []
        for a in articles:
            title = a.get("title", "")
            # Extract capitalized words and Chinese names
            words.extend(re.findall(r'[一-鿿]{2,4}', title))
        counter = Counter(words)
        return [w for w, _ in counter.most_common(top_n)]
