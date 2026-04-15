---
name: be-model
description: Create or update Pydantic models for request/response validation in backend/app/models/schema.py. Also creates corresponding TypeScript types in frontend/src/types/index.ts to keep them in sync.
argument-hint: ModelName
allowed-tools: Bash(cd backend*) Bash(cd frontend*) Read Write
---

Create a Pydantic model named `` and its TypeScript equivalent.

## Requirements

### Backend (Pydantic)
- Add to `backend/app/models/schema.py`
- Inherit from `pydantic.BaseModel`
- Type hints on all fields
- Add field validators where appropriate
- Use `Optional` for nullable fields
- Add docstring describing the model

### Frontend (TypeScript)
- Add matching interface to `frontend/src/types/index.ts`
- Field names should match the Pydantic model (camelCase in TS if snake_case in Python)
- Use strict TypeScript types (no `any`)

## Steps
1. Read existing models in `backend/app/models/schema.py`
2. Read existing types in `frontend/src/types/index.ts`
3. Add the Pydantic model
4. Add the matching TypeScript interface
5. Run `cd backend && mypy .` and `cd frontend && npm run lint` to verify
