---
name: debug-errors
description: Debug and fix errors in the codebase. Analyzes error messages, stack traces, or failing tests. Pass the error message or test name as argument.
argument-hint: error-message-or-test-name
context: fork
effort: high
allowed-tools: Bash(cd frontend*) Bash(cd backend*) Bash(grep *) Bash(find *) Read Write
---

Debug and fix: ``

## Process
1. **Reproduce**: Run the failing test or identify the error source
   - Frontend: `cd frontend && npm test -- --testPathPattern=<test>`
   - Backend: `cd backend && pytest -xvs tests/<test>`
2. **Analyze**: Read the error, stack trace, and relevant source files
3. **Root cause**: Identify the root cause (not just symptoms)
4. **Fix**: Make the minimal change needed to fix the issue
5. **Verify**: Re-run the test/command to confirm the fix works
6. **Side effects**: Run the full test suite to check for regressions
   - Frontend: `cd frontend && npm test`
   - Backend: `cd backend && pytest`

## Report back with
- Root cause explanation
- What was changed and why
- Test results after fix
