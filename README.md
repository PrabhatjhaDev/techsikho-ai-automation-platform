# TechSikho AI Automation Platform

AI-powered blog generation and SEO automation with Gemini API and Ollama fallback.

## Features
- AI blog post generation from topics
- SEO optimization (meta title, description, keywords)
- Draft management (create, list, update)
- Publish logging to multiple platforms
- Mock/demo mode (no API key required)
- Gemini and Ollama provider support

## Stack
- Backend: FastAPI, Python, SQLAlchemy, SQLite
- AI: Gemini API, Ollama, mock fallback

## Quick Start
```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

## API
- `GET /health`
- `POST /drafts/` - create draft
- `GET /drafts/` - list drafts
- `POST /generate/blog` - generate blog from topic
- `POST /generate/seo` - SEO optimization
- `POST /publish/` - publish draft to platform
- Swagger: http://localhost:8000/docs

## Tests
```bash
pytest -q
```

## Demo Mode
Set `AI_PROVIDER=mock` (default) for offline use. Set `AI_PROVIDER=gemini` + `GEMINI_API_KEY` for real AI.

## License
MIT