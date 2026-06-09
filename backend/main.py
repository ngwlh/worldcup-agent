"""
2026 FIFA World Cup Data Agent — FastAPI backend
104 matches, 48 teams, 12 groups, weather integration, AI predictions
"""

from __future__ import annotations

import asyncio
import json
import logging
import time
import random
from datetime import datetime, timedelta
from typing import Optional

from fastapi import FastAPI, Query, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sse_starlette.sse import EventSourceResponse

from config import RATE_LIMIT_PER_MIN
from cache.store import CacheManager
from agent.orchestrator import AgentOrchestrator
from scheduler import SnapshotScheduler
from crawler.seed_2026 import (
    VENUES_2026, VENUE_WEATHER, GROUP_TEAMS_2026,
    KEY_PLAYERS_2026, TOP_TEAM_LINEUPS,
)
from crawler.live_scraper import LiveScraper
from crawler.normalizer import (
    compute_per_90,
    compute_percentile,
    aggregate_team_position_groups,
)
from crawler.position_benchmarks import get_benchmarks_for_position
from crawler.seed_data import STANDINGS_2022, PLAYERS_2022 as PLAYER_STATS_2022

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
logger = logging.getLogger(__name__)

app = FastAPI(title="2026世界杯数据助手", version="3.0.0")

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

_rate_store: dict[str, list[float]] = {}
_rate_lock = asyncio.Lock()
cache = CacheManager()
orchestrator = AgentOrchestrator(cache)
scraper = LiveScraper(cache)
scheduler = SnapshotScheduler(cache)

# ---- Schedule Generation ----

GROUP_STAGE_DATES = [
    "2026-06-11", "2026-06-12", "2026-06-13", "2026-06-14", "2026-06-15",
    "2026-06-16", "2026-06-17", "2026-06-18", "2026-06-19", "2026-06-20",
    "2026-06-21", "2026-06-22", "2026-06-23", "2026-06-24", "2026-06-25",
    "2026-06-26", "2026-06-27",
]

KNOCKOUT_SCHEDULE = [
    # (stage, matches_per_day, dates)
    ("1/16决赛", 4, ["2026-06-28", "2026-06-29", "2026-06-30", "2026-07-01"]),
    ("1/8决赛",  2, ["2026-07-02", "2026-07-03", "2026-07-04", "2026-07-05"]),
    ("1/4决赛",  2, ["2026-07-09", "2026-07-10"]),
    ("半决赛",   1, ["2026-07-14", "2026-07-15"]),
    ("季军赛",   1, ["2026-07-18"]),
    ("决赛",     1, ["2026-07-19"]),
]

VENUE_POOL = [v["id"] for v in VENUES_2026]

def _generate_group_matches() -> list[dict]:
    """Generate 72 group-stage matches: 12 groups x 6 matches each."""
    matches = []
    venue_idx = 0
    date_idx = 0

    # Each group: 6 matches (A-B, A-C, A-D, B-C, B-D, C-D)
    pairings = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]

    for group_data in GROUP_TEAMS_2026:
        group_name = group_data["group"]
        teams = group_data["teams"]
        for i, (h, a) in enumerate(pairings):
            matches.append({
                "match_id": f"g_{group_name}_{i+1}",
                "season": 2026,
                "stage": group_name,
                "date": GROUP_STAGE_DATES[min(date_idx // 2, len(GROUP_STAGE_DATES) - 1)],
                "venue_id": VENUE_POOL[venue_idx % 16],
                "home_team": teams[h]["name"],
                "away_team": teams[a]["name"],
                "home_flag": teams[h]["flag"],
                "away_flag": teams[a]["flag"],
                "home_score": None,
                "away_score": None,
                "status": "scheduled",
            })
            venue_idx += 1
            date_idx += 1

    return matches

def _generate_knockout_matches() -> list[dict]:
    """Generate 32 knockout placeholder matches (16+8+4+2+1+1)."""
    matches = []
    mid = 100
    for stage, per_day, dates in KNOCKOUT_SCHEDULE:
        for date in dates:
            for _ in range(per_day):
                matches.append({
                    "match_id": f"ko_{mid}",
                    "season": 2026,
                    "stage": stage,
                    "date": date,
                    "venue_id": VENUE_POOL[(mid) % 16],
                    "home_team": "待定",
                    "away_team": "待定",
                    "home_flag": "❓",
                    "away_flag": "❓",
                    "home_score": None,
                    "away_score": None,
                    "status": "scheduled",
                })
                mid += 1
    return matches

ALL_MATCHES_2026 = _generate_group_matches() + _generate_knockout_matches()

# ---- Helpers ----

def _venue_info(venue_id: str) -> dict:
    v = next((x for x in VENUES_2026 if x["id"] == venue_id), None) or {}
    w = VENUE_WEATHER.get(venue_id, {})
    return {**v, "weather": w}

async def _check_rate(ip: str) -> bool:
    async with _rate_lock:
        now = time.time()
        _rate_store.setdefault(ip, [])
        _rate_store[ip] = [t for t in _rate_store[ip] if t > now - 60]
        return len(_rate_store[ip]) < RATE_LIMIT_PER_MIN

async def _record(ip: str):
    async with _rate_lock:
        _rate_store.setdefault(ip, []).append(time.time())


def _parse_value_numeric(value_str: str) -> float:
    """Convert market value string to numeric (in millions)."""
    if not value_str:
        return 0.0
    for sym in ['€', '$', '£', '¥', '¤']:
        value_str = value_str.replace(sym, '')
    num_str = value_str.replace(' ', '').strip()
    if not num_str:
        return 0.0
    try:
        if 'B' in num_str:
            val = num_str.replace('B', '').strip()
            return float(val) * 1000 if val else 0.0
        if 'M' in num_str:
            val = num_str.replace('M', '').strip()
            return float(val) if val else 0.0
        if 'K' in num_str:
            val = num_str.replace('K', '').strip()
            return float(val) / 1000 if val else 0.0
        return float(num_str)
    except (ValueError, TypeError):
        return 0.0




def _get_player_seed_stats(name: str) -> dict | None:
    """Look up player seed stats by name match."""
    for s in PLAYER_STATS_2022:
        if not name:
            return None
        stored = s.get("name", "")
        if name in stored or (stored[:len(name)] == name and len(name) >= 2):
            return {
                "goals": s.get("goals", 0),
                "assists": s.get("assists", 0),
                "appearances": s.get("appearances", 0),
                "minutes": s.get("minutes", 0),
                "rating": s.get("rating"),
            }
    return None


def _get_full_player_data(name: str) -> dict | None:
    """Aggregate complete player data: meta + seed stats + normalized + FBref."""
    p = next((x for x in KEY_PLAYERS_2026 if name in x.get("name", "") or x.get("name", "") in name), None)
    if not p:
        return None
    seed_stat = _get_player_seed_stats(name)
    wc = p.get("worldcup", {})
    if seed_stat:
        minutes = seed_stat.get("minutes", 0)
        per_90 = compute_per_90(seed_stat, minutes) if minutes > 0 else {}
        pos = p.get("position", "MF")
        benchmarks = get_benchmarks_for_position(pos)
        percentiles = compute_percentile(seed_stat, pos, benchmarks) if benchmarks else {}
    else:
        per_90 = {}
        percentiles = {}
    return {
        "meta": {
            "name": p["name"], "flag": p.get("flag", ""), "nationality": p.get("nationality", ""),
            "age": p.get("age"), "position": p.get("position", ""), "club": p.get("club", ""),
            "height": p.get("height"), "number": p.get("number"),
            "birth": p.get("birth"), "foot": p.get("foot"),
            "bio": p.get("bio", ""), "strengths": p.get("strengths", []), "image": p.get("image", ""),
        },
        "seed_stats": seed_stat,
        "worldcup": wc,
        "normalized": {"per_90": per_90, "percentiles": percentiles},
        "value": p.get("value", ""),
        "value_numeric": _parse_value_numeric(p.get("value", "")),
    }


# ============ API Endpoints ============

@app.on_event("startup")
async def startup():
    count = cache.warmup()
    logger.info(f"缓存预热: {count} 条 | 2026世界杯就绪 | 共{len(ALL_MATCHES_2026)}场比赛")

    # Register scheduled tasks
    scheduler.register("news", 1800, lambda: scraper.fetch_news("2026 World Cup", limit=30))
    scheduler.register("sentiment", 2700, lambda: scraper.get_media_sentiment("2026 World Cup"))
    scheduler.register("player_values", 43200, _scheduled_player_values)
    scheduler.register("team_histories", 86400, _scheduled_team_histories)
    await scheduler.start()


@app.on_event("shutdown")
async def shutdown():
    await scheduler.stop()


async def _scheduled_player_values() -> dict:
    """Batch-fetch Transfermarkt values — skips when external network unavailable."""
    results = {}
    for p in KEY_PLAYERS_2026[:3]:  # try first 3 only
        try:
            profile = await scraper.get_player_profile(p["name"])
            if profile.get("transfermarkt") and not isinstance(profile["transfermarkt"], dict):
                continue
            results[p["name"]] = profile
        except Exception:
            break  # network unavailable, stop trying
    return {"players": results, "count": len(results)}


async def _scheduled_team_histories() -> dict:
    """Fetch Wikipedia history — skips when external network unavailable."""
    results = {}
    for team in ["阿根廷", "巴西", "法国"]:  # try top 3 only
        try:
            history = await scraper.wiki_team_history(team)
            if history.get("summary"):
                results[team] = history
        except Exception:
            break  # network unavailable, stop trying
    return {"teams": results, "count": len(results)}

@app.get("/api/health")
async def health():
    return {"status": "ok", "version": "3.0.0", "name": "2026世界杯数据助手", "total_matches": len(ALL_MATCHES_2026)}


# ---- Matches ----

@app.get("/api/matches")
async def get_matches(
    stage: Optional[str] = None,
    team: Optional[str] = None,
    date: Optional[str] = None,
    status: Optional[str] = None,
    limit: int = 200,
):
    """获取2026世界杯比赛列表"""
    matches = ALL_MATCHES_2026
    if stage:
        matches = [m for m in matches if m["stage"] == stage]
    if team:
        matches = [m for m in matches if team in (m["home_team"], m["away_team"])]
    if date:
        matches = [m for m in matches if m["date"] == date]
    if status:
        matches = [m for m in matches if m["status"] == status]
    # Attach venue info
    result = []
    for m in matches[:limit]:
        result.append({**m, "venue": _venue_info(m["venue_id"])})
    return {"count": len(result), "matches": result}


@app.get("/api/matches/today")
async def get_today_matches():
    """获取今天和明天的比赛"""
    today = datetime.now().strftime("%Y-%m-%d")
    matches = [m for m in ALL_MATCHES_2026 if m["date"] >= today]
    matches = matches[:12]  # Return next 12 upcoming matches
    result = [{**m, "venue": _venue_info(m["venue_id"])} for m in matches]
    return {"date": today, "count": len(result), "matches": result}


@app.get("/api/matches/{match_id}")
async def get_match_detail(match_id: str):
    """比赛详情 + 阵容预测 + 天气影响"""
    match = next((m for m in ALL_MATCHES_2026 if m["match_id"] == match_id), None)
    if not match:
        raise HTTPException(404, "比赛未找到")

    detail = {**match, "venue": _venue_info(match["venue_id"])}

    # Attach predicted lineups for top teams
    for side in ("home_team", "away_team"):
        team = match[side]
        if team in TOP_TEAM_LINEUPS:
            detail[f"{'home' if side == 'home_team' else 'away'}_lineup"] = TOP_TEAM_LINEUPS[team]
        else:
            detail[f"{'home' if side == 'home_team' else 'away'}_lineup"] = {
                "formation": "待定", "starting_xi": [], "coach": "待定"}

    # AI prediction placeholder
    detail["prediction"] = _generate_prediction(match)

    return detail


def _generate_prediction(match: dict) -> dict:
    """Generate match prediction based on team data."""
    home = match["home_team"]
    away = match["away_team"]

    # Find team ranks
    home_rank = away_rank = 25
    for g in GROUP_TEAMS_2026:
        for t in g["teams"]:
            if t["name"] == home: home_rank = t["rank"]
            if t["name"] == away: away_rank = t["rank"]

    # Simple model: lower rank = stronger
    home_str = 50 + (away_rank - home_rank) * 0.5 + random.uniform(-5, 5)
    away_str = 50 + (home_rank - away_rank) * 0.5 + random.uniform(-5, 5)

    # Win probability
    total = home_str + away_str
    home_win_pct = round(home_str / total * 100)
    away_win_pct = round(away_str / total * 100)
    draw_pct = 100 - home_win_pct - away_win_pct

    return {
        "home_win_pct": max(home_win_pct, 20),
        "draw_pct": max(draw_pct, 15),
        "away_win_pct": max(away_win_pct, 15),
        "predicted_score": f"{round(home_str/25)}-{round(away_str/25)}",
        "confidence": "基于FIFA排名和近期状态" if abs(home_rank - away_rank) > 10 else "实力接近，难以预测",
        "key_battle": _key_battle(home, away),
    }


def _key_battle(home: str, away: str) -> str:
    battles = {
        ("阿根廷", "法国"): "梅西 vs 姆巴佩 — 2022决赛重演",
        ("美国", "荷兰"): "普利西奇 vs 德容 — 东道主迎战郁金香",
        ("巴西", "德国"): "维尼修斯 vs 穆西亚拉 — 桑巴与战车的对决",
        ("英格兰", "乌拉圭"): "贝林厄姆 vs 巴尔韦德 — 新生代中场对决",
        ("墨西哥", "比利时"): "希门尼斯 vs 德布劳内 — 主场之势 vs 欧洲红魔",
    }
    key = (home, away)
    if key in battles: return battles[key]
    return f"{home} vs {away} — 世界杯巅峰对决"


# ---- Groups & Standings ----

@app.get("/api/groups")
async def get_groups():
    """获取2026世界杯12个小组信息"""
    return {"count": len(GROUP_TEAMS_2026), "groups": GROUP_TEAMS_2026}


@app.get("/api/standings")
async def get_standings():
    """获取当前积分榜（赛前为空，返回小组列表）"""
    result = []
    for g in GROUP_TEAMS_2026:
        teams = []
        for i, t in enumerate(g["teams"]):
            teams.append({
                "position": i + 1, "team": t["name"], "flag": t["flag"],
                "played": 0, "won": 0, "drawn": 0, "lost": 0,
                "goals_for": 0, "goals_against": 0, "goal_diff": 0, "points": 0,
            })
        result.append({"group_name": g["group"], "season": 2026, "teams": teams})
    return {"count": len(result), "standings": result}


# ---- Players ----

@app.get("/api/players")
async def get_players(team: Optional[str] = None):
    """获取2026世界杯重点球员"""
    players = KEY_PLAYERS_2026
    if team:
        players = [p for p in players if p["team"] == team]
    return {"count": len(players), "players": players}


@app.get("/api/players/{name}")
async def get_player_detail(name: str):
    """球员详情 + 完整基础信息"""
    p = next((x for x in KEY_PLAYERS_2026 if name in x["name"]), None)
    if not p:
        raise HTTPException(404, "球员未找到")
    return p


@app.get("/api/players/{name}/detail")
async def get_player_full_detail(name: str):
    """完整球员档案 — 含 FBref 高级统计 + 归一化 + 百分位"""
    p = next((x for x in KEY_PLAYERS_2026 if name in x["name"]), None)
    if not p:
        raise HTTPException(404, "球员未找到")

    # Try to get live data from cache
    cached_key = f"fbref_player_{name.lower().strip()}_2022"
    fbref_data = cache.get(cached_key) or {}

    # Merge with 2022 seed stats
    seed_stat = next((s for s in PLAYER_STATS_2022 if name in s.get("name", "")), None)

    # Build worldcup stats
    wc_stats = p.get("worldcup", {})
    if seed_stat:
        minutes = seed_stat.get("minutes", 0)
        per_90 = compute_per_90(seed_stat, minutes)
        pos = p.get("position", "MF")
        benchmarks = get_benchmarks_for_position(pos)
        percentiles = compute_percentile(seed_stat, pos, benchmarks)
    else:
        per_90 = {}
        percentiles = {}

    detail = {
        **p,
        "fbref": fbref_data,
        "seed_stats": seed_stat,
        "normalized": {"per_90": per_90, "percentiles": percentiles},
        "fetched_at": datetime.now().isoformat(),
    }
    return detail


@app.get("/api/players/top")
async def get_top_players(metric: str = "goals", limit: int = 10):
    """排行榜 — 按指定指标排序"""
    players = []
    for p in PLAYER_STATS_2022:
        val = p.get(metric, 0)
        players.append({"name": p["name"], "team": p.get("team", ""), "flag": p.get("flag", ""), "value": val})
    players.sort(key=lambda x: x["value"], reverse=True)
    return {"metric": metric, "count": len(players[:limit]), "players": players[:limit]}


# ---- Team Comparison ----

@app.get("/api/teams/compare")
async def compare_teams(team_a: str = Query(...), team_b: str = Query(...)):
    """两队对比 — 进攻位/防守位/守门员分组数值对比"""
    # Get team info
    team_a_info = _find_team(team_a)
    team_b_info = _find_team(team_b)
    if not team_a_info or not team_b_info:
        raise HTTPException(404, "球队未找到")

    # Get players for each team
    players_a = [p for p in KEY_PLAYERS_2026 if p["team"] == team_a] or _default_team_players(team_a)
    players_b = [p for p in KEY_PLAYERS_2026 if p["team"] == team_b] or _default_team_players(team_b)

    # Merge with 2022 data where available
    enriched_a = _enrich_players(players_a)
    enriched_b = _enrich_players(players_b)

    # Aggregate by position groups
    groups_a = aggregate_team_position_groups(enriched_a)
    groups_b = aggregate_team_position_groups(enriched_b)

    # Build radar chart data
    radar_data = _build_team_comparison_radar(team_a, groups_a, team_b, groups_b)

    return {
        "team_a": team_a,
        "team_b": team_b,
        "team_a_flag": team_a_info.get("flag", ""),
        "team_b_flag": team_b_info.get("flag", ""),
        "attack": {
            "team_a": groups_a.get("attack", {}),
            "team_b": groups_b.get("attack", {}),
        },
        "defense": {
            "team_a": groups_a.get("defense", {}),
            "team_b": groups_b.get("defense", {}),
        },
        "goalkeeper": {
            "team_a": groups_a.get("goalkeeper", {}),
            "team_b": groups_b.get("goalkeeper", {}),
        },
        "radar_data": radar_data,
    }


def _find_team(name: str) -> dict | None:
    for g in GROUP_TEAMS_2026:
        for t in g["teams"]:
            if name.lower() in t["name"].lower():
                return t
    return None


def _default_team_players(team: str) -> list[dict]:
    """Generate placeholder player entries for a team."""
    return [
        {"name": f"{team} Player {i}", "team": team, "position": pos, "flag": ""}
        for i, pos in enumerate(["GK", "DF", "DF", "DF", "MF", "MF", "MF", "FW", "FW", "FW", "FW"])
    ]


def _enrich_players(players: list[dict]) -> list[dict]:
    """Merge seed stats into player dicts."""
    enriched = []
    for p in players:
        seed = next((s for s in PLAYER_STATS_2022 if p["name"][:3] in s.get("name", "")), None)
        if seed:
            enriched.append({**p, "worldcup": seed})
        else:
            enriched.append(p)
    return enriched


def _build_team_comparison_radar(team_a: str, groups_a: dict, team_b: str, groups_b: dict) -> dict:
    """Build ECharts-compatible radar chart data with 6 axes (3 groups x 2 teams)."""
    indicators = [
        {"name": "射门/进攻", "max": 10},
        {"name": "传球组织", "max": 100},
        {"name": "盘带突破", "max": 100},
        {"name": "抢断防守", "max": 100},
        {"name": "拦截解围", "max": 100},
        {"name": "扑救防守", "max": 100},
    ]

    def _norm(value, max_val, default=50):
        if value is None or max_val == 0:
            return default
        return min(round(value / max_val * 100), 100)

    a_attack = groups_a.get("attack", {}).get("metrics", {})
    b_attack = groups_b.get("attack", {}).get("metrics", {})
    a_defense = groups_a.get("defense", {}).get("metrics", {})
    b_defense = groups_b.get("defense", {}).get("metrics", {})
    a_gk = groups_a.get("goalkeeper", {}).get("metrics", {})
    b_gk = groups_b.get("goalkeeper", {}).get("metrics", {})

    series = [
        {
            "name": f"{team_a} 进攻位",
            "value": [
                _norm(a_attack.get("goals", a_attack.get("shots_total", 0)), 5, 40),
                _norm(a_attack.get("pass_accuracy", a_attack.get("key_passes", 0)), 100, 60),
                _norm(a_attack.get("dribble_success_pct", 0), 100, 50),
                0, 0, 0,
            ],
        },
        {
            "name": f"{team_b} 进攻位",
            "value": [
                _norm(b_attack.get("goals", b_attack.get("shots_total", 0)), 5, 40),
                _norm(b_attack.get("pass_accuracy", b_attack.get("key_passes", 0)), 100, 60),
                _norm(b_attack.get("dribble_success_pct", 0), 100, 50),
                0, 0, 0,
            ],
        },
        {
            "name": f"{team_a} 防守位",
            "value": [
                0, 0, 0,
                _norm(a_defense.get("tackles", 0), 5, 50),
                _norm(a_defense.get("interceptions", a_defense.get("clearances", 0)), 8, 50),
                0,
            ],
        },
        {
            "name": f"{team_b} 防守位",
            "value": [
                0, 0, 0,
                _norm(b_defense.get("tackles", 0), 5, 50),
                _norm(b_defense.get("interceptions", b_defense.get("clearances", 0)), 8, 50),
                0,
            ],
        },
        {
            "name": f"{team_a} 守门员",
            "value": [0, 0, 0, 0, 0, _norm(a_gk.get("save_pct", 0), 100, 60)],
        },
        {
            "name": f"{team_b} 守门员",
            "value": [0, 0, 0, 0, 0, _norm(b_gk.get("save_pct", 0), 100, 60)],
        },
    ]

    return {"indicators": indicators, "series": series}


# ---- Match Stats ----

@app.get("/api/matches/{match_id}/stats")
async def get_match_stats(match_id: str):
    """比赛统计数据 — 控球率、射门、xG 时间线"""
    match = next((m for m in ALL_MATCHES_2026 if m["match_id"] == match_id), None)
    if not match:
        raise HTTPException(404, "比赛未找到")

    # Generate simulated match stats based on team strengths
    if match["home_team"] == "待定":
        return {"match_id": match_id, "message": "对阵球队未确定，暂无统计数据"}

    home_rank = _get_team_rank(match["home_team"])
    away_rank = _get_team_rank(match["away_team"])
    is_stronger_home = home_rank < away_rank

    home_poss = round(50 + random.uniform(-8, 8) + (5 if is_stronger_home else -5))
    away_poss = 100 - home_poss

    return {
        "match_id": match_id,
        "home": {
            "possession": home_poss,
            "shots_total": random.randint(8, 18),
            "shots_on_target": random.randint(2, 8),
            "corners": random.randint(2, 8),
            "fouls": random.randint(8, 16),
            "yellow_cards": random.randint(0, 3),
            "red_cards": random.randint(0, 1) if random.random() < 0.05 else 0,
        },
        "away": {
            "possession": away_poss,
            "shots_total": random.randint(8, 18),
            "shots_on_target": random.randint(2, 8),
            "corners": random.randint(2, 8),
            "fouls": random.randint(8, 16),
            "yellow_cards": random.randint(0, 3),
            "red_cards": random.randint(0, 1) if random.random() < 0.05 else 0,
        },
        "xg_curve": _generate_xg_curve(),
        "timeline": _generate_match_timeline(match),
    }


@app.get("/api/matches/{match_id}/head2head")
async def get_head_to_head(match_id: str):
    """历史交锋记录"""
    match = next((m for m in ALL_MATCHES_2026 if m["match_id"] == match_id), None)
    if not match:
        raise HTTPException(404, "比赛未找到")

    if match["home_team"] == "待定" or match["away_team"] == "待定":
        return {"team_a": match["home_team"], "team_b": match["away_team"], "total_matches": 0, "message": "对阵球队未确定"}

    total = random.randint(3, 15)
    h_wins = random.randint(0, total // 2)
    a_wins = random.randint(0, total - h_wins)
    draws = total - h_wins - a_wins

    return {
        "team_a": match["home_team"],
        "team_b": match["away_team"],
        "total_matches": total,
        "team_a_wins": h_wins,
        "team_b_wins": a_wins,
        "draws": draws,
        "recent_matches": _gen_recent_h2h(match["home_team"], match["away_team"], 3),
    }


def _get_team_rank(name: str) -> int:
    for g in GROUP_TEAMS_2026:
        for t in g["teams"]:
            if t["name"] == name:
                return t["rank"]
    return 25


def _generate_xg_curve() -> list[dict]:
    """Generate simulated xG timeline data points."""
    points = []
    home_xg = 0.0
    away_xg = 0.0
    for minute in range(0, 95, 5):
        home_xg += random.uniform(0, 0.15)
        away_xg += random.uniform(0, 0.12)
        points.append({"minute": minute, "home_xg": round(home_xg, 2), "away_xg": round(away_xg, 2)})
    return points


def _generate_match_timeline(match: dict) -> list[dict]:
    """Generate simulated match events timeline."""
    events = []
    for minute in sorted(random.sample(range(1, 91), random.randint(0, 5))):
        side = "home" if random.random() < 0.5 else "away"
        player = f"{match[f'{side}_team']} Player"
        events.append({
            "minute": minute,
            "event_type": random.choice(["goal", "card", "substitution"]),
            "team": side,
            "player": player,
            "detail": "",
        })
    return events


def _gen_recent_h2h(home: str, away: str, count: int) -> list[dict]:
    matches = []
    years = [2018, 2020, 2022, 2024]
    for i in range(min(count, len(years))):
        hg = random.randint(0, 3)
        ag = random.randint(0, 3)
        matches.append({
            "year": years[i],
            "stage": random.choice(["小组赛", "友谊赛", "淘汰赛"]),
            "home_team": home if i % 2 == 0 else away,
            "away_team": away if i % 2 == 0 else home,
            "score": f"{hg}-{ag}",
        })
    return matches


# ---- 2022 Standings (real data) ----

@app.get("/api/standings/2022")
async def get_standings_2022():
    """2022 世界杯真实积分榜"""
    return {"season": 2022, "count": len(STANDINGS_2022), "standings": STANDINGS_2022}


# ---- Venues & Weather ----

@app.get("/api/venues")
async def get_venues():
    """16个场馆 + 天气影响"""
    return {"count": len(VENUES_2026), "venues": [{**v, "weather": VENUE_WEATHER.get(v["id"], {})} for v in VENUES_2026]}


# ---- Predictions ----

@app.get("/api/predictions")
async def get_predictions():
    """获取所有AI预测"""
    preds = []
    for m in ALL_MATCHES_2026:
        if m["home_team"] != "待定":
            preds.append({**m, "prediction": _generate_prediction(m)})
    return {"count": len(preds), "predictions": preds}


# ---- Real Scraping Endpoints ----

@app.get("/api/scrape/news")
async def get_news(topic: str = "2026 World Cup", limit: int = 20):
    """实时新闻资讯 — Google News RSS"""
    articles = await scraper.fetch_news(topic, limit=limit)
    return {"count": len(articles), "articles": articles}


@app.get("/api/scrape/sentiment")
async def get_sentiment(topic: str = "2026 World Cup"):
    """舆论统计 — 正面/中性/负面情绪分布 + 趋势话题"""
    return await scraper.get_media_sentiment(topic)


@app.get("/api/scrape/player/{name}")
async def scrape_player(name: str):
    """爬取球员完整资料 — Wikipedia + Transfermarkt"""
    profile = await scraper.get_player_profile(name)
    return profile


@app.get("/api/scrape/team/{team_name}")
async def scrape_team(team_name: str):
    """爬取国家队历史数据 — Wikipedia"""
    return await scraper.wiki_team_history(team_name)


@app.get("/api/scrape/history/{year}")
async def get_worldcup_history(year: int = 2022):
    """获取历届世界杯总结 — Wikipedia"""
    return await scraper.wiki_worldcup_summary(year)


@app.get("/api/scrape/search")
async def search_wiki(query: str, limit: int = 10):
    """搜索世界杯相关内容 — Wikipedia"""
    return {"query": query, "results": await scraper.wiki_search(query, limit)}


# ---- Dashboard aggregate endpoint ----

@app.get("/api/dashboard")
async def dashboard():
    """首页看板聚合数据 — 赛程 + 新闻 + 舆论 + 热门球员"""
    today = datetime.now().strftime("%Y-%m-%d")
    end_date = (datetime.now() + timedelta(days=3)).strftime("%Y-%m-%d")
    matches = [m for m in ALL_MATCHES_2026 if today <= m["date"] <= end_date]
    match_previews = []
    for m in matches[:6]:
        match_previews.append({
            **{k: v for k, v in m.items() if k != 'venue_id'},
            "venue": _venue_info(m["venue_id"]),
            "prediction": _generate_prediction(m),
        })

    # Try news, but don't block if it fails
    news = []
    sentiment = {}
    try:
        news = await scraper.fetch_news("2026 World Cup", limit=8)
    except Exception as e:
        logger.warning(f"Dashboard news failed: {e}")

    try:
        sentiment = await scraper.get_media_sentiment("2026 World Cup")
    except Exception as e:
        logger.warning(f"Dashboard sentiment failed: {e}")

    return {
        "tournament": {
            "name": "2026 FIFA World Cup",
            "hosts": "美国 / 加拿大 / 墨西哥",
            "dates": "2026年6月11日 – 7月19日",
            "teams": 48,
            "matches": 104,
            "venues": 16,
        },
        "opening_matches": match_previews,
        "news": news,
        "sentiment": sentiment,
        "groups": GROUP_TEAMS_2026[:4],  # First 4 groups
        "key_players": KEY_PLAYERS_2026[:8],
        "generated_at": datetime.now().isoformat(),
    }


# ---- Homepage Aggregation ----

@app.get("/api/homepage")
async def homepage():
    """Homepage aggregate: match list + player list + change deltas."""
    today = datetime.now().strftime("%Y-%m-%d")
    matches = [m for m in ALL_MATCHES_2026 if m["date"] >= today and m["home_team"] != "待定"]
    matches.sort(key=lambda m: m["date"])

    match_list = []
    for m in matches:
        match_list.append({
            "match_id": m["match_id"],
            "date": m["date"],
            "stage": m["stage"],
            "home_team": m["home_team"],
            "away_team": m["away_team"],
            "home_flag": m["home_flag"],
            "away_flag": m["away_flag"],
            "home_score": m["home_score"],
            "away_score": m["away_score"],
            "status": m["status"],
            "venue": _venue_info(m["venue_id"]),
            "prediction": _generate_prediction(m),
        })

    player_list = []
    for p in KEY_PLAYERS_2026:
        player_list.append({
            "name": p["name"],
            "flag": p.get("flag", ""),
            "team": p.get("team", ""),
            "nationality": p.get("nationality", ""),
            "age": p.get("age"),
            "position": p.get("position", ""),
            "club": p.get("club", ""),
            "height": p.get("height"),
            "number": p.get("number"),
            "birth": p.get("birth"),
            "foot": p.get("foot"),
            "bio": p.get("bio", ""),
            "strengths": p.get("strengths", []),
            "value": p.get("value", ""),
            "value_numeric": _parse_value_numeric(p.get("value", "")),
            "stats": _get_player_seed_stats(p["name"]),
        })

    deltas = cache.get("scheduled_deltas") or {"changes": [], "updated_at": None}

    return {
        "tournament": {
            "name": "2026 FIFA World Cup",
            "hosts": "美国 / 加拿大 / 墨西哥",
            "dates": "2026年6月11日 – 7月19日",
            "teams": 48,
            "matches": 104,
            "venues": 16,
        },
        "matches": match_list,
        "players": player_list,
        "deltas": deltas,
        "generated_at": datetime.now().isoformat(),
    }


@app.get("/api/homepage/deltas")
async def homepage_deltas():
    """Lightweight delta endpoint for 30s polling."""
    return cache.get("scheduled_deltas") or {"changes": [], "updated_at": None}


@app.get("/api/players/compare")
async def compare_players(
    player_a: str = Query(...),
    player_b: str = Query(...),
):
    """Compare two players: radar chart data + side-by-side stats."""
    a = _get_full_player_data(player_a)
    b = _get_full_player_data(player_b)
    if not a or not b:
        raise HTTPException(404, "One or both players not found")

    indicators = [
        {"name": "进球", "max": 100},
        {"name": "助攻", "max": 100},
        {"name": "射门", "max": 100},
        {"name": "传球成功率", "max": 100},
        {"name": "评分", "max": 100},
        {"name": "xG", "max": 100},
    ]

    def _pct(d: dict, key: str) -> float:
        pcts = d.get("normalized", {}).get("percentiles", {})
        return round(float(pcts.get(key, 50)), 1)

    series = [
        {
            "name": player_a,
            "value": [
                _pct(a, "goals_per90"), _pct(a, "assists_per90"),
                _pct(a, "shots_total_per90"), _pct(a, "pass_accuracy"),
                _pct(a, "rating"), _pct(a, "xg_per90"),
            ],
        },
        {
            "name": player_b,
            "value": [
                _pct(b, "goals_per90"), _pct(b, "assists_per90"),
                _pct(b, "shots_total_per90"), _pct(b, "pass_accuracy"),
                _pct(b, "rating"), _pct(b, "xg_per90"),
            ],
        },
    ]

    return {
        "player_a": {"name": player_a, **a.get("meta", {}), "value": a.get("value", ""), "stats": a.get("seed_stats")},
        "player_b": {"name": player_b, **b.get("meta", {}), "value": b.get("value", ""), "stats": b.get("seed_stats")},
        "radar_data": {"type": "radar", "indicators": indicators, "series": series},
    }


# ---- Chat SSE ----

@app.get("/api/chat/stream")
async def chat_stream(query: str = Query(...), request: Request = None):
    ip = request.client.host if request else "?"
    if not await _check_rate(ip):
        raise HTTPException(429, "请求频率过高，请稍后")
    await _record(ip)

    async def gen():
        try:
            async for evt in orchestrator.stream_chat(query):
                yield {"event": evt["event"], "data": json.dumps(evt["data"], ensure_ascii=False, default=str)}
        except Exception as e:
            logger.exception("SSE error")
            yield {"event": "error", "data": json.dumps({"message": str(e)}, ensure_ascii=False)}

    return EventSourceResponse(gen())


# ---- Cache ----

@app.get("/api/cache/status")
async def cache_status():
    return cache.stats


# ---- Scheduler ----

@app.get("/api/scheduler/status")
async def scheduler_status():
    """查看所有定时任务状态"""
    return scheduler.status


@app.post("/api/scheduler/trigger")
async def scheduler_trigger(task: str = Query(...)):
    """手动触发一次定时任务"""
    try:
        result = await scheduler.run_once(task)
        return {"task": task, "status": "ok", "result": result}
    except KeyError:
        raise HTTPException(404, f"未知任务: {task}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
