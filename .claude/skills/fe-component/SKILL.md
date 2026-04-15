---
name: fe-component
description: Create a new React Native functional component with TypeScript in frontend/src/components/. Generates the component file with proper imports, path aliases, and types.
argument-hint: ComponentName
allowed-tools: Bash(cd frontend*) Read Write
---

Create a new React Native component named ``.

## Requirements
- File location: `frontend/src/components/.tsx`
- Use functional component with React.FC typing
- Use named export (not default)
- Use path aliases for imports (@components, @types, etc.)
- TypeScript strict mode - define Props interface
- 2-space indentation, single quotes, trailing commas, semicolons
- Include basic StyleSheet if the component has visual elements
- Follow existing component patterns in `frontend/src/components/`

## Steps
1. Check if component already exists
2. Read existing components for style reference
3. Create the component file
4. Run `cd frontend && npm run lint` to verify no lint errors
