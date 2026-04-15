---
name: be-endpoint
description: Create a new FastAPI endpoint with route handler, Pydantic request/response models, and service layer function. Scaffolds the full backend stack for a new API feature.
argument-hint: endpoint-name
allowed-tools: Bash(cd backend*) Read Write
---

Create a new API endpoint for ``.

## Requirements
- Route handler in `backend/app/routes/api.py` (or new route file if appropriate)
- Pydantic request/response models in `backend/app/models/schema.py`
- Business logic in `backend/app/services/` (new file or existing)
- Type hints on all functions
- Use async/await for route handlers
- Parameterized queries for any database operations - NEVER string interpolation
- Validate inputs via Pydantic model
- Follow RESTful naming: GET for reads, POST for creates, PUT for updates, DELETE for deletes

## Steps
1. Read existing routes in `backend/app/routes/api.py` for patterns
2. Read existing schemas in `backend/app/models/schema.py`
3. Add Pydantic models for request/response
4. Add service function with business logic
5. Add route handler that calls service
6. Run `cd backend && black . && mypy . && pytest` to verify
