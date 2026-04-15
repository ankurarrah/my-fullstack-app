# AGENTS.md

> Cross-tool AI agent instructions for this repository.
> This file is consumed by OpenAI Codex, GitHub Copilot, and other AI tools that support AGENTS.md.

## Project Overview

Fullstack monorepo: React Native (TypeScript) frontend + Python (FastAPI) backend with AI/ML capabilities.

## Quick Reference

| Task | Command |
|------|---------- |
| Install frontend deps | `cd frontend && npm install` |
| Start frontend | `cd frontend && npm start` |
| Lint frontend | `cd frontend && npm run lint` |
| Test frontend | `cd frontend && npm test` |
| Install backend deps | `cd backend && pip install -r requirements.txt` |
| Start backend | `cd backend && python app/main.py` |
| Test backend | `cd backend && pytest` |
| Test with coverage | `cd backend && pytest --cov` |
| Format backend | `cd backend && black .` |
| Type-check backend | `cd backend && mypy .` |
| Full stack (Docker) | `docker-compose up --build` |

## Architecture

```
Frontend (React Native)          Backend (FastAPI)
Screen -> Hook (useApi)    ->    Route (api.py)
       -> Service (apiClient)    -> Service (ai_service.py)
                                    -> AI Module (model.py, prompts.py)
                                    -> Database (PostgreSQL / SQLite)
```

## Code Conventions

### TypeScript (frontend/)
- Strict mode, 2-space indent, 80-char width
- Single quotes, trailing commas, semicolons
- Functional components + hooks only
- Path aliases: @components, @screens, @hooks, @services, @navigation, @types, @utils
- Tests in `frontend/__tests__/` with `.test.tsx` suffix

### Python (backend/)
- Python 3.8+, 4-space indent
- Black (88 chars), isort, flake8, mypy
- Type hints on all functions
- Pydantic for request/response models
- Tests in `backend/tests/` with `test_` prefix

## Security

- No secrets in code - use environment variables (`.env.example` for reference)
- Parameterized database queries only
- Validate all inputs at API boundaries
- HTTPS for external calls
- Follow OWASP Top 10

## Key Files

- `frontend/src/services/apiClient.ts` - API client configuration
- `frontend/src/hooks/useApi.ts` - React hook for API calls
- `frontend/src/types/index.ts` - Shared TypeScript types
- `backend/app/routes/api.py` - API route definitions
- `backend/app/services/ai_service.py` - AI service layer
- `backend/app/models/schema.py` - Pydantic schemas
- `backend/ai/model.py` - ML model loading
- `backend/ai/prompts.py` - Prompt templates
- `.env.example` - Required environment variables
