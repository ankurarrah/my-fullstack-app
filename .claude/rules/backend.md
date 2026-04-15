---
paths:
  - "backend/**"
---
# Backend Rules (Python / FastAPI)

- Python 3.8+ required
- Use FastAPI for all new endpoints; route files go in `backend/app/routes/`
- All function signatures must have type hints (enforced by mypy)
- Use Pydantic models for request/response validation (`backend/app/models/schema.py`)
- Format with Black (88-char line length) - run `black .` before committing
- Sort imports with isort - run `isort .` before committing
- Lint with flake8, type-check with mypy
- 4-space indentation (enforced by `.editorconfig`)
- Tests go in `backend/tests/` using pytest; prefix test files with `test_`
- Business logic lives in `backend/app/services/`; routes should be thin
- AI/ML code lives in `backend/ai/` - keep model loading separate from inference
- Use `backend/ai/prompts.py` for prompt templates; never hardcode prompts in routes
- Database queries must use parameterized statements - never string interpolation
- Never import Flask; this project uses FastAPI (legacy Flask reference exists in requirements.txt)
