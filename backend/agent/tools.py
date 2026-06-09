"""
OpenAI Function Calling tool definitions for the World Cup Data Agent.
"""

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_player",
            "description": "Search for a single player's complete data including market value, World Cup stats, and career information.",
            "parameters": {
                "type": "object",
                "properties": {
                    "player_name": {
                        "type": "string",
                        "description": "The player's full name, e.g. 'Lionel Messi', 'Kylian Mbappe'",
                    },
                    "season": {
                        "type": "integer",
                        "description": "The World Cup season year, e.g. 2022, 2018",
                        "default": 2022,
                    },
                },
                "required": ["player_name"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "compare_players",
            "description": "Compare statistics of multiple players side by side. Returns structured data suitable for radar chart visualization.",
            "parameters": {
                "type": "object",
                "properties": {
                    "player_names": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "List of player names to compare, e.g. ['Lionel Messi', 'Cristiano Ronaldo']",
                    },
                    "metrics": {
                        "type": "array",
                        "items": {
                            "type": "string",
                            "enum": ["goals", "assists", "appearances", "minutes", "xG", "npxG", "rating", "market_value", "age"],
                        },
                        "description": "Specific metrics to compare. If omitted, compare all available metrics.",
                    },
                    "season": {
                        "type": "integer",
                        "description": "World Cup season year",
                        "default": 2022,
                    },
                },
                "required": ["player_names"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_team_stats",
            "description": "Get aggregated statistics for a national team including all squad players and team totals.",
            "parameters": {
                "type": "object",
                "properties": {
                    "team_name": {
                        "type": "string",
                        "description": "National team name in English, e.g. 'Argentina', 'France', 'Brazil'",
                    },
                    "season": {
                        "type": "integer",
                        "description": "World Cup season year",
                        "default": 2022,
                    },
                },
                "required": ["team_name"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_top_list",
            "description": "Get a leaderboard for a specific statistic, e.g. top goal scorers, most assists, highest market value.",
            "parameters": {
                "type": "object",
                "properties": {
                    "metric": {
                        "type": "string",
                        "enum": ["goals", "assists", "appearances", "minutes", "market_value", "rating"],
                        "description": "The metric to rank by",
                    },
                    "season": {
                        "type": "integer",
                        "description": "World Cup season year",
                        "default": 2022,
                    },
                    "limit": {
                        "type": "integer",
                        "description": "Number of top entries to return",
                        "default": 10,
                    },
                },
                "required": ["metric"],
            },
        },
    },
]


SYSTEM_PROMPT = """You are a World Cup data analyst agent. Your role is to provide accurate, data-driven answers about World Cup players and teams.

## Core Rules
1. **Never fabricate data.** If data is unavailable, say "该数据暂未爬取到" (The data has not been crawled yet).
2. **Cite your sources.** Always mention where data comes from (Transfermarkt, FBref, Wikipedia).
3. **Provide analysis in Chinese** unless the user asks in another language.
4. **When comparing players**, always include a radar chart data structure in your response.
5. **Structure numbers clearly.** Use bullet points or tables for statistics.

## Response Format
For each query, provide:
- `analysis`: A clear, concise text analysis (3-5 sentences for simple queries, up to 8 for comparisons)
- `chart_data`: (Optional) Structured data for frontend chart rendering. Use this format for comparisons:
  ```json
  {
    "type": "radar",
    "indicators": [{"name": "进球", "max": 10}, ...],
    "series": [{"name": "梅西", "value": [7, 3, ...]}, ...]
  }
  ```

## Data Sources
- **Transfermarkt**: Market value, club, age, position
- **FBref**: Advanced stats (xG, npxG, progressive passes, etc.)
- **Wikipedia**: Career summary, national team history

When data from a source is stale or missing, mark it with ⚠️ in your response."""
