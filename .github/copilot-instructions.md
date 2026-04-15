# GitHub Copilot Instructions

## Project Context

This is a fullstack monorepo with a React Native (TypeScript) frontend and Python (FastAPI) backend with AI/ML capabilities.

## Code Generation Preferences

### TypeScript (frontend/)
- Always use TypeScript strict mode - avoid `any`
- Use functional components with hooks, never class components
- Use named exports, not default exports
- Use path aliases: `@components`, `@screens`, `@hooks`, `@services`, `@navigation`, `@types`, `@utils`
- Prefer `const` over `let`; never use `var`
- Use async/await over raw Promises
- Destructure props in function parameters

### Python (backend/)
- Always include type hints on function parameters and return types
- Use Pydantic models for data validation
- Use async/await for FastAPI route handlers
- Follow Black formatting (88-char line length)
- Use f-strings for string formatting (but NEVER for SQL queries)
- Prefer list comprehensions over map/filter when readable

### Testing
- Frontend: Jest with React Native Testing Library patterns
- Backend: pytest with fixtures
- Test file naming: `*.test.tsx` (frontend), `test_*.py` (backend)
- Write tests that test behavior, not implementation details

### Naming
- React components: PascalCase (`HomeScreen`, `AppNavigator`)
- Hooks: camelCase with `use` prefix (`useApi`, `useAuth`)
- Python functions/variables: snake_case
- Python classes: PascalCase
- Constants: UPPER_SNAKE_CASE
- TypeScript interfaces/types: PascalCase with descriptive names

### Security
- Never hardcode secrets, API keys, or credentials
- Always parameterize database queries
- Validate and sanitize user input at API boundaries
- Use HTTPS for external API calls

### Imports
- Frontend: group by external, internal (@aliases), relative
- Backend: group by stdlib, third-party, local (isort handles this)
