---
name: review-pr
description: Review the current branch changes or a specific PR. Checks code quality, security, test coverage, and adherence to project conventions.
argument-hint: [branch-or-pr-number]
context: fork
agent: Explore
allowed-tools: Bash(git *) Bash(gh *) Bash(cd frontend*) Bash(cd backend*) Read
---

Review code changes for `` (or current branch if no argument).

## Review Checklist

### Code Quality
- [ ] TypeScript strict mode compliance (no `any` leaks)
- [ ] Python type hints on all functions
- [ ] Follows existing code patterns and conventions
- [ ] No unnecessary complexity or over-engineering

### Security
- [ ] No hardcoded secrets, API keys, or credentials
- [ ] Database queries use parameterized statements
- [ ] User inputs validated at API boundaries
- [ ] No XSS vectors in frontend rendering

### Testing
- [ ] New code has corresponding tests
- [ ] Tests cover happy path and error cases
- [ ] All tests pass: `cd frontend && npm test` and `cd backend && pytest`

### Style
- [ ] Frontend: ESLint + Prettier pass (`cd frontend && npm run lint`)
- [ ] Backend: Black + flake8 + mypy pass (`cd backend && black --check . && flake8 . && mypy .`)

## Steps
1. Get the diff: `git diff main...HEAD` or `gh pr diff `
2. Review each changed file against the checklist
3. Summarize findings with severity (critical/warning/suggestion)
