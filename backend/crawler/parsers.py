from __future__ import annotations

import json
import logging
from dataclasses import dataclass, field
from typing import Optional

logger = logging.getLogger(__name__)


@dataclass
class PlayerParseResult:
    source: str
    name: str
    success: bool = False
    data: Optional[dict] = None
    error: Optional[str] = None


# ---------- Transfermarkt ----------

TM_PLAYER_SEARCH = "https://www.transfermarkt.com/schnellsuche/elitespieler?query={query}&ajax=1"

def _extract_market_value(text: str) -> Optional[str]:
    if not text:
        return None
    return text.strip().replace("€", "").replace("€", "").strip()


def _fetcher_get(fetcher, url: str):
    """Unified fetch: StealthyFetcher uses .fetch(), Fetcher uses .get()."""
    if hasattr(fetcher, 'fetch'):
        return fetcher.fetch(url, headless=True)
    return fetcher.get(url)


def parse_transfermarkt_player(fetcher, name: str, season: int = 2022) -> PlayerParseResult:
    result = PlayerParseResult(source="transfermarkt", name=name)
    try:
        search_url = TM_PLAYER_SEARCH.format(query=name.replace(" ", "+"))
        resp = _fetcher_get(fetcher, search_url)
        logger.info(f"Transfermarkt search for '{name}' returned")
        if not resp:
            result.error = "Empty response from Transfermarkt"
            return result

        data = resp.json
        if isinstance(data, list) and len(data) > 0:
            player = data[0]
            result.data = {
                "name": player.get("name", name),
                "nationality": player.get("nationality", ""),
                "age": player.get("age"),
                "position": player.get("position", ""),
                "club": player.get("club", ""),
                "market_value": player.get("marketValue", ""),
            }
            result.success = True
        else:
            result.error = f"No results for '{name}' on Transfermarkt"
    except Exception as e:
        logger.exception(f"Transfermarkt parse error for '{name}'")
        result.error = str(e)
    return result


# ---------- FBref ----------

FBREF_SEARCH = "https://fbref.com/en/search/search.fcgi?search={query}"
FBREF_BASE = "https://fbref.com"

# CSS table IDs on the player stat page
FBREF_TABLES = {
    "standard":   "stats_standard",
    "shooting":   "stats_shooting",
    "passing":    "stats_passing",
    "defense":    "stats_defense",
    "possession": "stats_possession",
    "gca":        "stats_gca",
    "keeper":     "stats_keeper",
}

# Column header -> normalized key mapping for each table
# Values are (normalized_key, transform_fn_or_None)
# "None" transform means keep as-is (usually float or int)

def _to_float(v: str) -> float | None:
    try: return float(v.replace(",", ""))
    except (ValueError, AttributeError): return None

def _to_int(v: str) -> int | None:
    try: return int(v.replace(",", ""))
    except (ValueError, AttributeError): return None

# Standard table columns we care about
STANDARD_COLS = {
    "Gls":   ("goals", _to_int),
    "Ast":   ("assists", _to_int),
    "Min":   ("minutes", _to_int),
    "MP":    ("appearances", _to_int),
    "Starts": ("games_starts", _to_int),
    "90s":   ("nineties", _to_float),
    "xG":    ("xg", _to_float),
    "npxG":  ("npxg", _to_float),
    "xAG":   ("xa", _to_float),
    "CrdY":  ("yellow_cards", _to_int),
    "CrdR":  ("red_cards", _to_int),
    "PK":    ("pens_made", _to_int),
    "PKatt": ("pens_att", _to_int),
    "Gls-PK":("non_penalty_goals", _to_int),
}

SHOOTING_COLS = {
    "Sh":    ("shots_total", _to_int),
    "SoT":   ("shots_on_target", _to_int),
    "SoT%":  ("shots_on_target_pct", _to_float),
    "Sh/90": ("shots_per90", _to_float),
    "G/Sh":  ("goals_per_shot", _to_float),
    "G/SoT": ("goals_per_sot", _to_float),
    "Dist":  ("avg_shot_distance", _to_float),
}

PASSING_COLS = {
    "Cmp":   ("passes_completed", _to_int),
    "Att":   ("passes_attempted", _to_int),
    "Cmp%":  ("pass_accuracy", _to_float),
    "PrgP":  ("progressive_passes", _to_int),
    "KP":    ("key_passes", _to_int),
    "1/3":   ("passes_into_final_third", _to_int),
    "PPA":   ("passes_into_penalty_area", _to_int),
    "CrsPA": ("crosses_into_penalty", _to_int),
    "PrgDist": ("progressive_pass_distance", _to_float),
}

DEFENSE_COLS = {
    "Tkl":   ("tackles", _to_int),
    "TklW":  ("tackles_won", _to_int),
    "Int":   ("interceptions", _to_int),
    "Clr":   ("clearances", _to_int),
    "Blocks": ("blocks", _to_int),
    "Sh":    ("blocked_shots", _to_int),
    "Tkl+Int": ("tackles_plus_interceptions", _to_int),
    "Won":   ("aerial_duels_won", _to_int),
    "Lost":  ("aerial_duels_lost", _to_int),
    "Won%":  ("aerial_win_pct", _to_float),
    "Tkl%":  ("tackle_pct", _to_float),
}

POSSESSION_COLS = {
    "Touches": ("touches", _to_int),
    "Succ":    ("dribbles_completed", _to_int),
    "Att":     ("dribbles_attempted", _to_int),
    "Succ%":   ("dribble_success_pct", _to_float),
    "Carries": ("carries", _to_int),
    "PrgC":    ("progressive_carries", _to_int),
    "CPA":     ("carries_into_penalty", _to_int),
    "Mis":     ("miscontrols", _to_int),
    "Dis":     ("dispossessed", _to_int),
    "Rec":     ("pass_targets_received", _to_int),
}

GCA_COLS = {
    "SCA":     ("sca", _to_int),
    "SCA90":   ("sca_per90", _to_float),
    "GCA":     ("gca", _to_int),
    "GCA90":   ("gca_per90", _to_float),
    "PassLive": ("pass_live_sca", _to_int),
    "PassDead": ("pass_dead_sca", _to_int),
    "Drib":    ("dribble_sca", _to_int),
    "Sh":      ("shot_sca", _to_int),
    "Fld":     ("fouled_sca", _to_int),
}

KEEPER_COLS = {
    "GA":    ("goals_against", _to_int),
    "GA90":  ("goals_against_per90", _to_float),
    "SoTA":  ("shots_on_target_against", _to_int),
    "Saves": ("saves", _to_int),
    "Save%": ("save_pct", _to_float),
    "W":     ("wins", _to_int),
    "D":     ("draws", _to_int),
    "L":     ("losses", _to_int),
    "CS":    ("clean_sheets", _to_int),
    "CS%":   ("clean_sheet_pct", _to_float),
    "PKatt": ("penalties_faced", _to_int),
    "PKSv":  ("penalties_saved", _to_int),
}

# Group table_id -> column mapping
TABLE_META = {
    "stats_standard":   ("standard", STANDARD_COLS),
    "stats_shooting":   ("shooting", SHOOTING_COLS),
    "stats_passing":    ("passing", PASSING_COLS),
    "stats_defense":    ("defensive", DEFENSE_COLS),
    "stats_possession": ("possession", POSSESSION_COLS),
    "stats_gca":        ("gca", GCA_COLS),
    "stats_keeper":     ("goalkeeper", KEEPER_COLS),
}


def _parse_fbref_table(page, table_id: str) -> dict | None:
    """Parse a single FBref stat table by its HTML id, returning the totals row."""
    try:
        table = page.css(f"#{table_id}")
        if not table:
            return None
        table = table[0]

        # Get header row to map column names
        thead = table.css("thead tr")
        if not thead:
            return None

        # Collect column header texts (short form, e.g. "Gls", "Ast")
        headers = []
        for th in thead[-1].css("th"):
            headers.append(th.text.strip() if hasattr(th, 'text') else str(th).strip())

        # Find the last tbody row (totals row)
        tbody_rows = table.css("tbody tr")
        if not tbody_rows:
            return None
        totals_row = tbody_rows[-1]

        cells = totals_row.css("th, td")
        row_data = {}
        for i, cell in enumerate(cells):
            if i >= len(headers):
                break
            row_data[headers[i]] = cell.text.strip() if hasattr(cell, 'text') else str(cell).strip()

        # Get metadata label from first th
        first_th = totals_row.css("th")
        row_label = first_th[0].text.strip() if first_th and hasattr(first_th[0], 'text') else ""

        return {"label": row_label, "raw": row_data}
    except Exception as e:
        logger.warning(f"FBref table {table_id} parse error: {e}")
        return None


def _normalize_table(raw_table: dict | None, col_map: dict) -> dict:
    """Convert raw FBref column values using column mapping, return clean dict."""
    if not raw_table:
        return {}
    raw = raw_table.get("raw", {})
    result = {}
    for src_col, (target_key, transform) in col_map.items():
        val = raw.get(src_col)
        if val is not None and val != "":
            result[target_key] = transform(val) if transform else val
    return result


def parse_fbref_player(fetcher, name: str, season: int = 2022) -> PlayerParseResult:
    """Parse comprehensive FBref player statistics across 6 stat categories.

    Flow:
    1. Search FBref for player name
    2. Find player profile link in search results
    3. Fetch player profile page
    4. Parse each stat table (standard, shooting, passing, defense, possession, gca, keeper)
    5. Return normalized data
    """
    result = PlayerParseResult(source="fbref", name=name)
    try:
        # Step 1: Search
        search_url = FBREF_SEARCH.format(query=name.replace(" ", "+"))
        search_page = _fetcher_get(fetcher, search_url)
        if not search_page:
            result.error = "Empty response from FBref search"
            return result

        # Step 2: Find player link
        player_url = None
        search_links = search_page.css("a[href*='/en/players/']")
        if search_links:
            href = search_links[0].attrib.get("href", "")
            player_url = FBREF_BASE + href if href.startswith("/") else href
        else:
            # Try section links (search results are in sections)
            section_links = search_page.css(".search-item-name a")
            if section_links:
                href = section_links[0].attrib.get("href", "")
                player_url = FBREF_BASE + href if href.startswith("/") else href

        if not player_url:
            result.error = f"No player profile link found for '{name}' on FBref"
            return result

        logger.info(f"FBref player URL for '{name}': {player_url}")

        # Step 3: Fetch player profile page
        profile = _fetcher_get(fetcher, player_url)
        if not profile:
            result.error = f"Empty response from FBref player page for '{name}'"
            return result

        # Step 4: Parse each stat table
        stats: dict[str, dict] = {}
        for table_id, (category, col_map) in TABLE_META.items():
            raw = _parse_fbref_table(profile, table_id)
            if raw:
                stats[category] = _normalize_table(raw, col_map)

        if not stats.get("standard"):
            result.error = f"No standard stats table found for '{name}' on FBref"
            return result

        result.data = {
            "name": name,
            "source": "fbref",
            "season": season,
            **stats,
        }
        result.success = True
    except Exception as e:
        logger.exception(f"FBref parse error for '{name}'")
        result.error = str(e)
    return result


# ---------- Wikipedia ----------

WIKI_API = "https://en.wikipedia.org/w/api.php"

def _wiki_query_params(title: str) -> dict:
    return {
        "action": "query",
        "format": "json",
        "titles": title,
        "prop": "extracts|pageimages",
        "exintro": "1",
        "explaintext": "1",
        "piprop": "thumbnail",
        "pithumbsize": "300",
    }

def parse_wikipedia_player(fetcher, name: str, season: int = 2022) -> PlayerParseResult:
    result = PlayerParseResult(source="wikipedia", name=name)
    try:
        title = f"{name} (footballer)"
        query = _wiki_query_params(title)
        query_string = "&".join(f"{k}={v}" for k, v in query.items())
        url = f"{WIKI_API}?{query_string}"
        resp = _fetcher_get(fetcher, url)
        logger.info(f"Wikipedia fetch for '{name}' returned")
        if not resp:
            result.error = "Empty response from Wikipedia"
            return result

        data = resp.json
        pages = data.get("query", {}).get("pages", {})
        if pages:
            _, extract = next(iter(pages.items()))
            result.data = {
                "name": name,
                "title": extract.get("title", ""),
                "extract": (extract.get("extract", "") or "")[:1000],
                "thumbnail": extract.get("thumbnail", {}).get("source", ""),
            }
            result.success = True
        else:
            result.error = f"No Wikipedia article for '{name}'"
    except Exception as e:
        logger.exception(f"Wikipedia parse error for '{name}'")
        result.error = str(e)
    return result
