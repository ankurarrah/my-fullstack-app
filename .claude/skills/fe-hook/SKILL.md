---
name: fe-hook
description: Create a custom React hook in frontend/src/hooks/. Generates a typed hook with proper state management and cleanup.
argument-hint: useHookName
allowed-tools: Bash(cd frontend*) Read Write
---

Create a custom React hook named ``.

## Requirements
- File location: `frontend/src/hooks/.ts`
- Name must start with `use` (React hooks convention)
- TypeScript with full type annotations on parameters and return type
- Use named export
- Include cleanup in useEffect if applicable
- Follow patterns from `frontend/src/hooks/useApi.ts`
- If it calls the API, use `apiClient` from `@services/apiClient`

## Steps
1. Read `frontend/src/hooks/useApi.ts` for patterns
2. Create the hook file
3. Export from hooks index if one exists
4. Run `cd frontend && npm run lint` to verify
