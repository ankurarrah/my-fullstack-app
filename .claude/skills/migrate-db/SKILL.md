---
name: migrate-db
description: Create or apply a database migration. Generates SQL migration files and updates Pydantic models to match the new schema.
argument-hint: migration-description
disable-model-invocation: true
allowed-tools: Bash(cd backend*) Read Write
---

Create a database migration for: ``

## Requirements
- Migration must be reversible (include up and down)
- Use parameterized statements - NEVER string interpolation in SQL
- Update Pydantic models in `backend/app/models/schema.py` to match new schema
- Update TypeScript types in `frontend/src/types/index.ts` if API response shape changes

## Steps
1. Understand the current schema from models and existing migrations
2. Design the migration (what tables/columns to add/modify/remove)
3. Write the migration SQL (up and down)
4. Update Pydantic models to reflect new schema
5. Update TypeScript types if API contracts change
6. Run `cd backend && pytest` to verify nothing breaks

## Safety
- This skill is manual-invoke only (not auto-triggered)
- Always review the generated SQL before applying
- Back up data before running destructive migrations
