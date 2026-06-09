from __future__ import annotations

from datetime import datetime
from typing import Optional
from pydantic import BaseModel


# ---------- Player ----------

class PlayerMeta(BaseModel):
    name: str = ""
    nationality: str = ""
    age: Optional[int] = None
    position: str = ""
    height: Optional[str] = None
    club: Optional[str] = None
    number: Optional[int] = None
    flag: str = ""
    birth: Optional[str] = None
    foot: Optional[str] = None
    bio: Optional[str] = None
    strengths: list[str] = []
    image: Optional[str] = None


class MarketData(BaseModel):
    value: Optional[str] = None
    currency: str = "EUR"


class WorldCupStats(BaseModel):
    season: int = 2022
    team: str = ""
    appearances: int = 0
    goals: int = 0
    assists: int = 0
    minutes: int = 0
    xG: Optional[float] = None
    npxG: Optional[float] = None
    rating: Optional[float] = None
    shots: int = 0
    shots_on_target: int = 0
    passes: int = 0
    pass_accuracy: Optional[float] = None
    yellow_cards: int = 0
    red_cards: int = 0
    fouls: int = 0


class PlayerStandard(BaseModel):
    meta: PlayerMeta
    market: MarketData = MarketData()
    worldcup: WorldCupStats = WorldCupStats()
    source: list[str] = []
    fetched_at: str = ""


# ---------- Match ----------

class GoalEvent(BaseModel):
    player: str = ""
    minute: int = 0
    penalty: bool = False
    own_goal: bool = False


class CardEvent(BaseModel):
    player: str = ""
    minute: int = 0
    card_type: str = ""  # yellow / red


class MatchEvent(BaseModel):
    goals: list[GoalEvent] = []
    cards: list[CardEvent] = []
    substitutions: list[dict] = []


class LineupPlayer(BaseModel):
    name: str = ""
    number: int = 0
    position: str = ""


class Lineup(BaseModel):
    formation: str = ""
    starting_xi: list[LineupPlayer] = []
    substitutes: list[LineupPlayer] = []
    coach: str = ""


class Match(BaseModel):
    match_id: str = ""
    season: int = 2022
    stage: str = ""          # Group A / Round of 16 / Quarter-final / etc.
    date: str = ""
    venue: str = ""
    home_team: str = ""
    away_team: str = ""
    home_score: Optional[int] = None
    away_score: Optional[int] = None
    home_flag: str = ""
    away_flag: str = ""
    home_lineup: Optional[Lineup] = None
    away_lineup: Optional[Lineup] = None
    events: MatchEvent = MatchEvent()
    status: str = ""         # scheduled / live / finished
    fetched_at: str = ""


# ---------- Standings ----------

class TeamStanding(BaseModel):
    position: int = 0
    team: str = ""
    flag: str = ""
    played: int = 0
    won: int = 0
    drawn: int = 0
    lost: int = 0
    goals_for: int = 0
    goals_against: int = 0
    goal_diff: int = 0
    points: int = 0


class GroupStandings(BaseModel):
    group_name: str = ""
    season: int = 2022
    teams: list[TeamStanding] = []


# ---------- Advanced Player Stats ----------

class FbrefStats(BaseModel):
    standard: dict = {}
    shooting: dict = {}
    passing: dict = {}
    defensive: dict = {}
    possession: dict = {}
    gca: dict = {}
    goalkeeper: dict = {}


class NormalizedStats(BaseModel):
    per_90: dict = {}
    percentiles: dict = {}


class PlayerDetail(PlayerStandard):
    fbref: FbrefStats = FbrefStats()
    normalized: NormalizedStats = NormalizedStats()
    similar_players: list[dict] = []


# ---------- Team Comparison ----------

class PositionGroupStats(BaseModel):
    """Aggregated stats for one position group (attack/defense/goalkeeper)."""
    group_name: str = ""  # "attack", "defense", "goalkeeper"
    player_count: int = 0
    metrics: dict = {}  # e.g. {"goals_per90": 1.2, "shot_accuracy": 45.3, ...}


class TeamComparison(BaseModel):
    team_a: str = ""
    team_b: str = ""
    team_a_flag: str = ""
    team_b_flag: str = ""
    attack: dict = {}   # {"team_a": PositionGroupStats, "team_b": PositionGroupStats}
    defense: dict = {}
    goalkeeper: dict = {}
    radar_data: dict = {}  # ECharts-compatible radar chart data


# ---------- Match Stats ----------

class TeamMatchStats(BaseModel):
    possession: float = 0.0
    shots_total: int = 0
    shots_on_target: int = 0
    corners: int = 0
    fouls: int = 0
    yellow_cards: int = 0
    red_cards: int = 0
    offsides: int = 0
    passes: int = 0
    pass_accuracy: float = 0.0


class MatchTimelineEvent(BaseModel):
    minute: int = 0
    event_type: str = ""  # goal, card, substitution
    team: str = ""  # home / away
    player: str = ""
    detail: str = ""


class XGPoint(BaseModel):
    minute: int = 0
    home_xg: float = 0.0
    away_xg: float = 0.0


class MatchStats(BaseModel):
    match_id: str = ""
    home: TeamMatchStats = TeamMatchStats()
    away: TeamMatchStats = TeamMatchStats()
    timeline: list[MatchTimelineEvent] = []
    xg_curve: list[XGPoint] = []


class HeadToHead(BaseModel):
    team_a: str = ""
    team_b: str = ""
    total_matches: int = 0
    team_a_wins: int = 0
    team_b_wins: int = 0
    draws: int = 0
    recent_matches: list[dict] = []


# ---------- Scheduler ----------

class ScheduleTask(BaseModel):
    name: str = ""
    interval_s: int = 0
    last_run: Optional[float] = None
    next_run: Optional[float] = None
    status: str = "pending"


class SchedulerStatus(BaseModel):
    tasks: dict[str, ScheduleTask] = {}
    log: list[dict] = []


# ---------- API ----------

class ChatRequest(BaseModel):
    query: str


class SSEEvent(BaseModel):
    event: str
    data: dict | str


class CacheStatus(BaseModel):
    l1: dict = {}
    snapshot_count: int = 0
