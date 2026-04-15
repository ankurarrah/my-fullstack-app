# My Fullstack App

Monorepo with React Native frontend and Python/FastAPI backend, featuring AI/ML capabilities (PyTorch, Transformers).

## Project Structure

- `frontend/` — React Native + TypeScript (Expo-compatible)
- `backend/` — Python FastAPI with AI/ML services
  - `backend/app/` — API routes, models, services
  - `backend/ai/` — ML model loading and prompt management
- `docker-compose.yml` — Orchestrates frontend, backend, and PostgreSQL

## Build & Run

### Frontend
```bash
cd frontend
npm install
npm start          # Start Metro dev server
```

### Backend
```bash
cd backend
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python app/main.py  # Starts FastAPI on port 5000
```

### Docker (full stack)
```bash
docker-compose up --build   # Frontend :3000, Backend :5000, Postgres :5432
```

## Test Commands

### Frontend
```bash
cd frontend && npm test              # Jest with React Native cd frontend && npm test              # Jest with React Native cd fron
`````````` backend &&`````````` backend &&`````````` backend &&`````````` backend &&```       # With coverage
cd backend && black --check . cd backend && b check
cd backend && black --check . cd backend && b check
 backend && flake8 .               # Lint
```

## Code Convent## Code Convent## Code Convent## Code Convent## Cole## Code Convent## Code Convent## Code Convent## Code Conventh## Code Convent## Code Convent## Code Convent## Code Convent## Cole## Co `@## Code Conve`@screens`, `@ho## Co `@## Codes`, `## Code Con`## Code Convent## Code Convent## Code Connts with## Cks only ##  no c## C components
- ESLint: `@react-native-community` config + `@typescript-eslint`

### Python (Backend)
- Python 3.8+, 4-space indentation
- Black formatter (88-char line- Blach)
- isort for import ordering
- flake8 for linting, mypy for type checking
- Type hints required on all function signatures
- Pydantic models for request/response schemas

### General
- `.editorconfig` enforces indentation and line endings
- Husky pre-commit: runs frontend lint + tests
- Husky pre-push: runs full test suite (frontend + backend)

## Architecture

- **Frontend**: Screen → Hook (`useApi`) → Service (`apiClient`) → Backend API
- **Backend**: Route (`api.py`) → Service (`ai_service.py`) �- **Backend**: Route (`api.py`) → Service (`ai_service.py`) �- **Backend**: Route (`api.py`) → Service (`ai_service.py`) �- **Backend**: Route (`api.py`) → Service (`ai_service.py`) �- **Backend**: Route (`api.py`) → Service (`ai_service.py`) �- **Backend**: Route (`api.py`) → Service (`ai_service.py`) �- **Backend**: Route (`api.va- **Backend**: Route (`api.py`) → Servicen string
- `SECRET_KEY` — Application secret
- `API_KEY` — External API key
- `API_KEY` — External API key
cret
 w w w w w w w w w w w w w - P w w w w w w w w w w w w w - P w w w w w w Pre-push hooks run full test suite
- Dependabot manages weekly dependency updates (npm + pip)
- CI runs on GitHub Actions for both frontend and backend
