---
paths:
  - "frontend/**"
---
# Frontend Rules (React Native / TypeScript)

- TypeScript strict mode is enabled - do not use `any` unless absolutely necessary
- 2-space indentation, 80-char print width (Prettier)
- Single quotes, trailing commas, semicolons (Prettier config in `.prettierrc`)
- Functional components with hooks only - no class components
- Use path aliases for imports: `@components`, `@screens`, `@hooks`, `@services`, `@navigation`, `@types`, `@utils`
- Components go in `frontend/src/components/`
- Screens go in `frontend/src/screens/`
- Custom hooks go in `frontend/src/hooks/`
- API calls go through `frontend/src/services/apiClient.ts` via the `useApi` hook
- Types and interfaces go in `frontend/src/types/index.ts`
- Tests go in `frontend/__tests__/` using Jest; suffix test files with `.test.tsx`
- ESLint config extends `@react-native-community` with TypeScript parser
- Run `npm run lint` and `npm test` before committing (also enforced by Husky pre-commit)
- Navigation is managed via React Navigation in `frontend/src/navigation/AppNavigator.tsx`
