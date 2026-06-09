import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o")
OPENAI_MODEL_MINI = os.getenv("OPENAI_MODEL_MINI", "gpt-4o-mini")

CRAWL_DELAY = float(os.getenv("CRAWL_DELAY", "3.0"))
CRAWL_MAX_CONCURRENT = int(os.getenv("CRAWL_MAX_CONCURRENT", "2"))
CACHE_TTL = int(os.getenv("CACHE_TTL", "3600"))
RATE_LIMIT_PER_MIN = int(os.getenv("RATE_LIMIT_PER_MIN", "10"))

SNAPSHOT_DIR = os.path.join(os.path.dirname(__file__), "snapshots")
