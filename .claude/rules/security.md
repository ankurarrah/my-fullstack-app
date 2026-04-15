# Security Rules

These rules apply to ALL code in the repository.

- Never commit secrets, API keys, tokens, or passwords to the repository
- Use environment variables for all sensitive configuration (see `.env.example`)
- Database queries must use parameterized statements - never string interpolation or f-strings for SQL
- Sanitize and validate all user inputs at API boundaries (use Pydantic on backend, validate on frontend)
- Escape all dynamic content rendered in UI to prevent XSS
- Use HTTPS for all external API calls
- Do not log sensitive data (passwords, tokens, PII)
- Dependencies should be kept up to date (Dependabot is configured for weekly updates)
- Docker containers should not run as root in production
- CORS should be explicitly configured - do not use wildcard origins in production
- Follow OWASP Top 10 guidelines for web application security
