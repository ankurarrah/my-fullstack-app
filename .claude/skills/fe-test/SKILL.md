---
name: fe-test
description: Create a Jest test file for a React Native component or hook. Generates test with React Native Testing Library patterns in frontend/__tests__/.
argument-hint: ComponentOrHookName
allowed-tools: Bash(cd frontend*) Read Write
---

Create a test file for ``.

## Requirements
- File location: `frontend/__tests__/.test.tsx`
- Use Jest with React Native Testing Library
- Import from `@testing-library/react-native`
- Test behavior, not implementation details
- Include: render test, user interaction test, edge case test
- Use `describe`/`it` blocks with descriptive names
- Mock API calls and navigation as needed
- Follow patterns in existing test files in `frontend/__tests__/`

## Steps
1. Read the source file to understand the component/hook API
2. Read existing tests for patterns
3. Create the test file
4. Run `cd frontend && npm test -- --testPathPattern=` to verify
