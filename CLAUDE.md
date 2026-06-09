# World Cup Data Agent

Full-stack application: Scrapling-powered web crawler → LLM Agent with Function Calling → React premium UI with real-time SSE streaming charts.

## Quick Start

```bash
# Backend
cd backend
pip install -r requirements.txt
cp .env.example .env  # add OPENAI_API_KEY
uvicorn main:app --reload

# Frontend
cd frontend
npm install
npm run dev
```

## Architecture

- **Backend**: FastAPI + Scrapling + OpenAI + sse-starlette
- **Frontend**: React 18 + TypeScript + Tailwind CSS + ECharts + Framer Motion
- **Cache**: In-memory LRU + local JSON snapshots (no database)
