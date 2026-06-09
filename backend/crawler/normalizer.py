"""Data normalization: per-90 conversion, percentile ranking, team position-group aggregation."""

from __future__ import annotations


def compute_per_90(stats: dict, minutes: int | None) -> dict:
    """Convert counting stats to per-90-minute rates."""
    if not minutes or minutes <= 0:
        return {}
    factor = 90.0 / minutes
    per90 = {}
    count_fields = {
        "goals", "assists", "shots_total", "shots_on_target",
        "passes_completed", "passes_attempted", "key_passes",
        "progressive_passes", "passes_into_final_third",
        "tackles", "tackles_won", "interceptions", "clearances",
        "blocks", "aerial_duels_won", "aerial_duels_lost",
        "dribbles_completed", "dribbles_attempted",
        "progressive_carries", "carries_into_penalty",
        "miscontrols", "dispossessed", "sca", "gca",
        "saves", "goals_against",
    }
    for field in count_fields:
        if field in stats and stats[field] is not None:
            val = stats[field]
            per90[f"{field}_per90"] = round(val * factor, 2)
    return per90


def compute_percentile(player_stats: dict, position: str,
                       benchmarks: dict | None = None) -> dict:
    """Compute percentile rank vs position benchmarks.

    Returns dict of {metric_name: percentile_int} (0-100).
    Higher percentile = better (for positive stats).
    """
    if not benchmarks:
        return {}
    result = {}
    pos_bench = benchmarks.get(position, {})
    for metric, value in player_stats.items():
        if metric not in pos_bench or value is None:
            continue
        thresholds = pos_bench[metric]  # {10: 0.1, 25: 0.3, 50: 0.5, ...}
        # Find which percentile bucket the value falls into
        pct = _interpolate_percentile(value, thresholds)
        result[f"{metric}_pct"] = pct
    return result


def _interpolate_percentile(value: float, thresholds: dict[int, float]) -> int:
    """Given {pct: threshold_value}, find the percentile for the given value."""
    sorted_pcts = sorted(thresholds.items())  # [(10, 0.1), (25, 0.3), ...]
    if value >= sorted_pcts[-1][1]:
        return sorted_pcts[-1][0]
    if value <= sorted_pcts[0][1]:
        return sorted_pcts[0][0]
    for i in range(len(sorted_pcts) - 1):
        lo_pct, lo_val = sorted_pcts[i]
        hi_pct, hi_val = sorted_pcts[i + 1]
        if lo_val <= value <= hi_val:
            ratio = (value - lo_val) / (hi_val - lo_val) if hi_val != lo_val else 0
            return round(lo_pct + ratio * (hi_pct - lo_pct))
    return 50


# Position group mapping
POSITION_GROUPS = {
    # Goalkeepers
    "GK": "goalkeeper",
    "Goalkeeper": "goalkeeper",
    # Defenders
    "DF": "defense",
    "CB": "defense",
    "RB": "defense",
    "LB": "defense",
    "RWB": "defense",
    "LWB": "defense",
    "Defender": "defense",
    "Centre-Back": "defense",
    "Right-Back": "defense",
    "Left-Back": "defense",
    # Defensive midfielders
    "DM": "defense",
    "CDM": "defense",
    "Defensive Midfield": "defense",
    # Midfielders
    "MF": "attack",
    "CM": "attack",
    "LM": "attack",
    "RM": "attack",
    "Midfielder": "attack",
    "Central Midfield": "attack",
    "Left Midfield": "attack",
    "Right Midfield": "attack",
    # Attacking midfielders
    "AM": "attack",
    "CAM": "attack",
    "Attacking Midfield": "attack",
    # Forwards
    "FW": "attack",
    "ST": "attack",
    "CF": "attack",
    "LW": "attack",
    "RW": "attack",
    "Forward": "attack",
    "Centre-Forward": "attack",
    "Left Winger": "attack",
    "Right Winger": "attack",
    "Second Striker": "attack",
}


def classify_position_group(position: str) -> str:
    """Map a raw position string to 'attack', 'defense', or 'goalkeeper'."""
    return POSITION_GROUPS.get(position, "attack")  # default to attack for unknown


def aggregate_team_position_groups(players: list[dict]) -> dict:
    """Aggregate player stats into 3 position groups with averages.

    Args:
        players: List of player dicts, each with 'position' and stats.

    Returns:
        {"attack": {"player_count": N, "metrics": {...}},
         "defense": {...},
         "goalkeeper": {...}}
    """
    groups = {"attack": [], "defense": [], "goalkeeper": []}

    metric_keys = [
        "goals", "assists", "shots_total", "shots_on_target",
        "pass_accuracy", "key_passes", "progressive_passes",
        "tackles", "interceptions", "clearances",
        "aerial_win_pct", "dribble_success_pct",
        "save_pct", "clean_sheets", "goals_against",
    ]

    for p in players:
        pos = p.get("position", p.get("meta", {}).get("position", ""))
        group = classify_position_group(pos)
        # Flatten stats from nested structure
        stats = {}
        if "fbref" in p:
            for cat in ("standard", "shooting", "passing", "defensive", "possession", "goalkeeper"):
                if cat in p["fbref"]:
                    stats.update(p["fbref"][cat])
        # Also check worldcup stats
        if "worldcup" in p:
            wc = p["worldcup"]
            stats.update({k: v for k, v in wc.items() if v is not None})

        groups[group].append(stats)

    result = {}
    for group_name, stats_list in groups.items():
        if not stats_list:
            result[group_name] = {"player_count": 0, "metrics": {}}
            continue
        metrics = {}
        for key in metric_keys:
            values = [s[key] for s in stats_list if key in s and s[key] is not None]
            if values:
                metrics[key] = round(sum(values) / len(values), 2)
        result[group_name] = {
            "player_count": len(stats_list),
            "metrics": metrics,
        }
    return result
