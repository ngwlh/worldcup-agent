"""
Streaming orchestrator: intent recognition → crawl dispatch → progressive SSE events → LLM analysis.
"""
from __future__ import annotations

import json
import logging
from typing import AsyncIterator

from openai import AsyncOpenAI

from config import OPENAI_API_KEY, OPENAI_MODEL, OPENAI_MODEL_MINI
from agent.tools import TOOLS, SYSTEM_PROMPT
from cache.store import CacheManager
from crawler.live_scraper import LiveScraper

logger = logging.getLogger(__name__)


class AgentOrchestrator:
    def __init__(self, cache: CacheManager):
        self.client = AsyncOpenAI(api_key=OPENAI_API_KEY)
        self.scraper = LiveScraper(cache)
        self.cache = cache

    async def stream_chat(self, query: str) -> AsyncIterator[dict]:
        yield {"event": "intent", "data": {"query": query}}

        # Determine what tools to call via LLM
        tool_calls = await self._plan_tools(query)
        yield {"event": "progress", "data": {"step": "planning", "tools": tool_calls}}

        # Execute tool calls — each yields progressive events
        all_data = []
        for tc in tool_calls:
            name = tc["name"]
            args = json.loads(tc.get("arguments", "{}"))

            if name == "search_player":
                player_name = args.get("player_name", "")
                yield {"event": "progress", "data": {"step": "crawling", "tool": name, "target": player_name}}
                try:
                    profile = await self.scraper.get_player_profile(player_name)
                    yield {"event": "partial_data", "data": {"player": player_name, "profile": profile}}
                    all_data.append({"tool": name, "player": player_name, "data": profile})
                except Exception as e:
                    logger.warning(f"search_player failed for {player_name}: {e}")

            elif name == "compare_players":
                player_names = args.get("player_names", [])
                yield {"event": "progress", "data": {"step": "crawling", "tool": name, "targets": player_names}}
                for pn in player_names:
                    try:
                        profile = await self.scraper.get_player_profile(pn)
                        yield {"event": "partial_data", "data": {"player": pn, "profile": profile}}
                        all_data.append({"tool": name, "player": pn, "data": profile})
                    except Exception as e:
                        logger.warning(f"compare_players failed for {pn}: {e}")

            elif name == "get_team_stats":
                team_name = args.get("team_name", "")
                yield {"event": "progress", "data": {"step": "crawling", "tool": name, "target": team_name}}
                try:
                    history = await self.scraper.wiki_team_history(team_name)
                    yield {"event": "partial_data", "data": {"team": team_name, "history": history}}
                    all_data.append({"tool": name, "team": team_name, "data": history})
                except Exception as e:
                    logger.warning(f"get_team_stats failed for {team_name}: {e}")

            elif name == "get_top_list":
                metric = args.get("metric", "goals")
                season = args.get("season", 2022)
                limit = args.get("limit", 10)
                yield {"event": "progress", "data": {"step": "crawling", "tool": name, "target": f"top_{metric}"}}
                try:
                    summary = await self.scraper.wiki_worldcup_summary(season)
                    all_data.append({"tool": name, "metric": metric, "season": season, "limit": limit, "data": {"summary": summary}})
                except Exception as e:
                    logger.warning(f"get_top_list failed: {e}")

        # Build chart data from collected results
        chart_data = self._build_chart_data(all_data)

        # Stream LLM analysis
        yield {"event": "progress", "data": {"step": "analyzing"}}
        analysis_prompt = self._build_analysis_prompt(query, all_data)
        async for chunk in self._stream_llm(analysis_prompt):
            yield {"event": "analysis_chunk", "data": chunk}

        if chart_data:
            yield {"event": "chart", "data": chart_data}

        yield {"event": "done", "data": {"total_sources": len(all_data)}}

    async def _plan_tools(self, query: str) -> list[dict]:
        try:
            response = await self.client.chat.completions.create(
                model=OPENAI_MODEL_MINI,
                messages=[
                    {"role": "system", "content": "You are a tool planner. Decide which function(s) to call for a World Cup data query. Output only valid function call JSON."},
                    {"role": "user", "content": query},
                ],
                tools=TOOLS,
                tool_choice="auto",
                temperature=0.1,
            )
            msg = response.choices[0].message
            if msg.tool_calls:
                return [{"name": tc.function.name, "arguments": tc.function.arguments} for tc in msg.tool_calls]
        except Exception as e:
            logger.warning(f"Tool planning failed: {e}")

        return [{"name": "search_player", "arguments": json.dumps({"player_name": query})}]

    async def _stream_llm(self, prompt: str) -> AsyncIterator[str]:
        try:
            stream = await self.client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt},
                ],
                stream=True,
                temperature=0.7,
            )
            async for chunk in stream:
                delta = chunk.choices[0].delta
                if delta.content:
                    yield delta.content
        except Exception as e:
            logger.warning(f"LLM stream failed: {e}")
            yield f"\n\n(分析暂时不可用: {e})"

    def _build_analysis_prompt(self, query: str, all_data: list[dict]) -> str:
        data_json = json.dumps(all_data, ensure_ascii=False, indent=2, default=str)
        return f"""User question: {query}

Collected data from multiple sources:
{data_json}

Based on the above data, provide a thorough analysis. If some data points are missing, note that explicitly."""

    def _build_chart_data(self, all_data: list[dict]) -> dict | None:
        compare_items = [d for d in all_data if d.get("tool") == "compare_players"]
        if not compare_items:
            player_items = [d for d in all_data if d.get("tool") == "search_player"]
            if len(player_items) >= 2:
                compare_items = player_items
            else:
                return None

        metric_names = {
            "goals": "进球", "assists": "助攻", "appearances": "出场",
            "minutes": "分钟(百)", "rating": "评分", "market_value": "身价",
        }
        indicators = [{"name": v, "max": 10} for v in metric_names.values()]
        series_data = []
        for item in compare_items:
            d = item.get("data", {})
            player_name = item.get("player", d.get("name", "Unknown"))
            values = [
                d.get("worldcup", {}).get("goals", 0) or 0,
                d.get("worldcup", {}).get("assists", 0) or 0,
                d.get("worldcup", {}).get("appearances", 0) or 0,
                (d.get("worldcup", {}).get("minutes", 0) or 0) / 100,
                d.get("worldcup", {}).get("rating", 0) or 0,
                d.get("market", {}).get("value_euro", 0) or 0,
            ]
            series_data.append({"name": player_name, "value": values})

        return {"type": "radar", "indicators": indicators, "series": series_data}
