---
name: be-test
description: Create a pytest test file for a backend service or route. Generates tests with fixtures, mocking, and edge cases in backend/tests/.
argument-hint: module-name
allowed-tools: Bash(cd backend*) Read Write
---

Create tests for backend module ``.

## Requirements
- File location: `backend/tests/test_.py`
- Use pytest with fixtures
- Mock external dependencies (database, AI models, external APIs)
- Test happy path, error cases, and edge cases
- Use descriptive test names: `test_<function>_<scenario>_<expected>`
- Type hints on test functions
- Follow patterns in existing test files in `backend/tests/`

## Steps
1. Read the source module to understand the API surface
2. Read existing tests for fixture and mocking patterns
3. Create the test file with comprehensive test cases
4. Run `cd backend && pytest tests/test_.py -v` to verify
