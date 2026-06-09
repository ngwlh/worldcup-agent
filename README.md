# World Cup Data Agent

世界杯数据智能代理 —— Full-stack application：Scrapling 网络爬虫 → LLM Agent（Function Calling）→ React 高级 UI（实时 SSE 流式图表）。

## 技术栈 Tech Stack

| 层级 | 技术 |
|------|------|
| 后端框架 | FastAPI + Uvicorn |
| 爬虫引擎 | Scrapling |
| AI 代理 | OpenAI SDK（Function Calling） |
| 实时通信 | sse-starlette（Server-Sent Events） |
| 前端框架 | React 18 + TypeScript |
| 样式 | Tailwind CSS + Framer Motion |
| 图表 | ECharts |
| 缓存 | 内存 LRU + 本地 JSON 快照 |

## 快速开始 Quick Start

### 环境要求

- Python 3.10+
- Node.js 18+

### 后端 Backend

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env  # 编辑 .env，填入你的 OPENAI_API_KEY
uvicorn main:app --reload
```

### 前端 Frontend

```bash
cd frontend
npm install
npm run dev
```

访问 `http://localhost:5173` 即可使用。

### 一键启动（Windows）

```bash
start.bat
```

## 配置 Configuration

在 `backend/.env` 中配置：

| 变量 | 说明 | 默认值 |
|------|------|--------|
| `OPENAI_API_KEY` | OpenAI API 密钥（必填） | - |
| `OPENAI_MODEL` | 主模型 | `gpt-4o` |
| `OPENAI_MODEL_MINI` | 轻量模型 | `gpt-4o-mini` |
| `CRAWL_DELAY` | 爬虫延迟（秒） | `3.0` |
| `CRAWL_MAX_CONCURRENT` | 最大并发爬取数 | `2` |
| `CACHE_TTL` | 缓存有效期（秒） | `3600` |
| `RATE_LIMIT_PER_MIN` | 每分钟请求限制 | `10` |

## 项目结构 Project Structure

```
worldcup-agent/
├── backend/
│   ├── agent/          # LLM Agent 编排与工具调用
│   ├── cache/          # 内存 LRU 缓存
│   ├── crawler/        # Scrapling 爬虫引擎与数据规范化
│   ├── models/         # Pydantic 数据模型
│   ├── scheduler/      # 后台定时任务
│   ├── config.py       # 环境变量配置
│   └── main.py         # FastAPI 入口
├── frontend/
│   └── src/
│       ├── components/ # UI 组件（chat/dashboard/home/player/ui）
│       ├── hooks/      # 自定义 Hooks
│       ├── lib/        # API 封装、类型定义、标签
│       └── pages/      # 页面组件
├── start.bat           # Windows 一键启动脚本
└── CLAUDE.md           # Claude Code 配置
```

## License

MIT License - 详见 [LICENSE](LICENSE) 文件。
