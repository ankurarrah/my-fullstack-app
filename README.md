# My Fullstack App

This project is a fullstack application featuring a React Native frontend and a Python backend. It is designed to demonstrate best practices in modern web development.

## Project Structure

```
my-fullstack-app
├── frontend          # React Native frontend
│   ├── src          # Source files for the frontend
│   ├── __tests__     # Test files for the frontend
│   ├── .eslintrc.js  # ESLint configuration
│   ├── .prettierrc   # Prettier configuration
│   ├── app.json      # React Native app configuration
│   ├── babel.config.js # Babel configuration
│   ├── metro.config.js # Metro bundler configuration
│   ├── index.js      # Entry point for the frontend
│   ├── package.json   # Frontend dependencies and scripts
│   └── tsconfig.json  # TypeScript configuration
├── backend           # Python backend
│   ├── app          # Application code
│   ├── tests        # Test files for the backend
│   ├── ai           # AI-related files
│   ├── requirements.txt # Python dependencies
│   ├── pyproject.toml # Project metadata
│   └── Dockerfile    # Docker configuration for the backend
├── .github          # GitHub workflows and configurations
├── .husky           # Git hooks for pre-commit and pre-push
├── .gitignore       # Files to ignore in Git
├── .editorconfig    # Editor configuration for consistent formatting
├── .env.example     # Example environment variables
├── docker-compose.yml # Docker Compose configuration
├── CLAUDE.md        # Claude Code - main AI agent instructions
├── AGENTS.md        # Cross-tool AI agent instructions
├── .cursorrules     # Cursor IDE rules
├── .clinerules      # Cline VS Code extension rules
├── .windsurfrules   # Windsurf IDE rules
├── .aider.conf.yml  # Aider terminal agent config
├── .claude/         # Claude Code rules directory
│   └── rules/      # Path-scoped rules (backend, frontend, security)
├── CLAUDE.md        # Claude Code - main AI agent instructions
├── AGENTS.md        # Cross-tool AI agent instructions
├── .cursorrules     # Cursor IDE rules
├── .clinerules      # Cline VS Code extension rules
├── .windsurfrules   # Windsurf IDE rules
├── .aider.conf.yml  # Aider terminal agent config
├── .claude/         # Claude Code rules directory
│   └── rules/      # Path-scoped rules (backend, frontend, security)
└── README.md        # Project documentation
```

## Getting Started

### Prerequisites

- Node.js and npm for the frontend
- Python 3.x for the backend
- Docker for containerization

### Frontend Setup

1. Navigate to the `frontend` directory:
   ```
   cd frontend
   ```

2. Install dependencies:
   ```
   npm install
   ```

3. Start the development server:
   ```
   npm start
   ```

### Backend Setup

1. Navigate to the `backend` directory:
   ```
   cd backend
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

5. Run the backend server:
   ```
   python app/main.py
   ```

### Running Tests

- Frontend tests:
  ```
  cd frontend
  npm test
  ```

- Backend tests:
  ```
  cd backend
  pytest
  ```

## AI Agent Configuration

This repository is configured as a scaffold for AI coding agents. The following configuration files provide project context and coding conventions to various AI tools:

| File | Tool | Description |
|------|------|-------------|
| CLAUDE.md | Claude Code | Main project instructions, commands, conventions, architecture |
| .claude/rules/backend.md | Claude Code | Python/FastAPI rules (loaded only for backend files) |
| .claude/rules/frontend.md | Claude Code | React Native/TypeScript rules (loaded only for frontend files) |
| .claude/rules/security.md | Claude Code | Security rules (always loaded) |
| AGENTS.md | OpenAI Codex / Multi-tool | Cross-tool agent instructions with command reference |
| .github/copilot-instructions.md | GitHub Copilot | Code generation preferences, naming, testing conventions |
| .cursorrules | Cursor | Project context and coding rules for Cursor IDE |
| .clinerules | Cline | Project context and coding rules for Cline VS Code extension |
| .windsurfrules | Windsurf | Project context and coding rules for Windsurf IDE |
| .aider.conf.yml | Aider | Terminal agent config (git settings, lint/test commands) |

### Customizing for Your Project

1. Update CLAUDE.md with your project-specific commands, conventions, and architecture
2. Update path-scoped rules in .claude/rules/ to match your directory structure
3. Update AGENTS.md with your command reference table and key files
4. Update tool-specific files (.cursorrules, .clinerules, .windsurfrules) with your conventions
5. Uncomment and configure .aider.conf.yml lint/test commands for your stack
6. Personal overrides go in CLAUDE.local.md (gitignored)

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any improvements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for details.