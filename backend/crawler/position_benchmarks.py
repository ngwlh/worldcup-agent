"""Position-specific percentile benchmarks for player stats.

Values are based on FBref data for top-5 European leagues + international tournaments.
Each dict maps: percentile -> threshold value (higher = better for positive stats).

For negative stats (cards, fouls, etc.), values are inverted: lower raw value = higher percentile.
"""

# Benchmarks for FW (Forwards): per-90 rates
FW_BENCHMARKS = {
    "goals_per90":        {10: 0.05, 25: 0.15, 50: 0.30, 75: 0.55, 90: 0.85},
    "assists_per90":      {10: 0.02, 25: 0.08, 50: 0.18, 75: 0.32, 90: 0.50},
    "shots_per90":        {10: 1.0,  25: 1.8,  50: 2.5,  75: 3.5,  90: 4.8},
    "shots_on_target_pct":{10: 20.0, 25: 30.0, 50: 38.0, 75: 48.0, 90: 58.0},
    "xg_per90":           {10: 0.08, 25: 0.20, 50: 0.35, 75: 0.55, 90: 0.80},
    "key_passes_per90":   {10: 0.3,  25: 0.6,  50: 1.0,  75: 1.6,  90: 2.5},
    "dribble_success_pct":{10: 30.0, 25: 42.0, 50: 55.0, 75: 66.0, 90: 78.0},
    "progressive_carries_per90": {10: 1.0, 25: 2.0, 50: 3.5, 75: 5.5, 90: 8.0},
}

# Benchmarks for MF (Midfielders): per-90 rates
MF_BENCHMARKS = {
    "goals_per90":         {10: 0.02, 25: 0.06, 50: 0.12, 75: 0.22, 90: 0.38},
    "assists_per90":       {10: 0.02, 25: 0.06, 50: 0.14, 75: 0.25, 90: 0.42},
    "pass_accuracy":       {10: 72.0, 25: 78.0, 50: 84.0, 75: 89.0, 90: 93.0},
    "key_passes_per90":    {10: 0.4,  25: 0.8,  50: 1.3,  75: 2.0,  90: 3.0},
    "progressive_passes_per90": {10: 2.0, 25: 4.0, 50: 6.5, 75: 9.0, 90: 12.0},
    "tackles_per90":       {10: 0.8,  25: 1.4,  50: 2.0,  75: 2.8,  90: 3.8},
    "interceptions_per90": {10: 0.3,  25: 0.6,  50: 1.0,  75: 1.5,  90: 2.2},
    "dribble_success_pct": {10: 45.0, 25: 58.0, 50: 70.0, 75: 80.0, 90: 89.0},
}

# Benchmarks for DF (Defenders): per-90 rates
DF_BENCHMARKS = {
    "pass_accuracy":        {10: 68.0, 25: 76.0, 50: 83.0, 75: 89.0, 90: 94.0},
    "tackles_per90":        {10: 0.8,  25: 1.3,  50: 1.8,  75: 2.5,  90: 3.5},
    "interceptions_per90":  {10: 0.6,  25: 1.0,  50: 1.5,  75: 2.2,  90: 3.2},
    "clearances_per90":     {10: 1.5,  25: 2.5,  50: 4.0,  75: 5.8,  90: 8.0},
    "aerial_win_pct":       {10: 42.0, 25: 52.0, 50: 62.0, 75: 72.0, 90: 82.0},
    "blocks_per90":         {10: 0.5,  25: 0.8,  50: 1.2,  75: 1.8,  90: 2.5},
    "progressive_passes_per90": {10: 1.5, 25: 3.0, 50: 5.0, 75: 7.5, 90: 10.5},
}

# Benchmarks for GK (Goalkeepers): per-90 / percentage
GK_BENCHMARKS = {
    "save_pct":             {10: 58.0, 25: 65.0, 50: 72.0, 75: 78.0, 90: 84.0},
    "clean_sheet_pct":      {10: 12.0, 25: 22.0, 50: 34.0, 75: 46.0, 90: 58.0},
    "goals_against_per90":  {10: 0.50, 25: 0.75, 50: 1.10, 75: 1.50, 90: 2.00},
    "pass_accuracy":        {10: 50.0, 25: 62.0, 50: 74.0, 75: 84.0, 90: 92.0},
    "penalties_saved_pct":  {10: 5.0,  25: 12.0, 50: 20.0, 75: 30.0, 90: 42.0},
}

# Map position prefix to benchmark
POSITION_BENCHMARKS = {
    "FW": FW_BENCHMARKS,
    "MF": MF_BENCHMARKS,
    "DF": DF_BENCHMARKS,
    "GK": GK_BENCHMARKS,
    # Aliases
    "ST": FW_BENCHMARKS,
    "CF": FW_BENCHMARKS,
    "LW": FW_BENCHMARKS,
    "RW": FW_BENCHMARKS,
    "CM": MF_BENCHMARKS,
    "AM": MF_BENCHMARKS,
    "LM": MF_BENCHMARKS,
    "RM": MF_BENCHMARKS,
    "DM": DF_BENCHMARKS,
    "CB": DF_BENCHMARKS,
    "RB": DF_BENCHMARKS,
    "LB": DF_BENCHMARKS,
    "RWB": DF_BENCHMARKS,
    "LWB": DF_BENCHMARKS,
}


def get_benchmarks_for_position(position: str) -> dict:
    """Return the appropriate percentile benchmark for a given position."""
    for prefix, bench in POSITION_BENCHMARKS.items():
        if position.upper().startswith(prefix):
            return bench
    return MF_BENCHMARKS  # default
