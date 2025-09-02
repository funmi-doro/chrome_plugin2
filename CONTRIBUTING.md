# Contributing to MyLane Job Assistant

Thanks for your interest in contributing! This document explains how to set up your environment, coding standards, and how to propose changes.

## Development Environment
- Python: 3.11+ (3.13 works; asyncpg is skipped there)
- Create a virtual environment in the project root:
  - macOS/Linux:
    - python3 -m venv .venv
    - source .venv/bin/activate
  - Windows (PowerShell):
    - py -3 -m venv .venv
    - .venv\Scripts\Activate.ps1
- Install dependencies:
  - pip install -r requirements.txt
- Run the dev server:
  - uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
- Load the Chrome extension from the `extension/` directory via chrome://extensions.

## Project Structure
```
app/           # FastAPI app and routes
templates/     # Jinja templates (server-rendered UI)
static/        # Static assets (SVGs)
extension/     # Chrome extension (MV3) popup and assets
```

## Design Principles
- Server-side rendering first: All UI and components are generated in the backend using Jinja.
- Minimal client-side JS: Only used to trigger events (HTMX on pages, extension popup navigation).
- Mock-first development: Until DB is introduced, all routes return mock data.
- Accessibility: Favor semantic HTML and high-contrast UI defaults.

## Coding Guidelines
- Python
  - Use FastAPI for endpoints and dependency injection.
  - Keep business logic in the backend; keep handlers thin and testable.
  - Prefer async endpoints; avoid blocking I/O.
- Templates
  - Use Jinja blocks and includes for reuse; keep shared layout in templates/base.html.
  - Keep the panel layout within 30% width and 50% height of viewport.
- Styling
  - Use Tailwind via CDN; prefer utility classes.
- HTMX
  - Use hx-post and hx-target for actions; return small HTML fragments.

## Commit Messages
- Use concise, descriptive messages:
  - feat: Add new route X
  - fix: Resolve error Y
  - docs: Update README/CONTRIBUTING
  - refactor: Move logic to service Z

## Branching Model
- main: stable branch
- feature/*: features and experiments
- fix/*: bug fixes
- docs/*: documentation-only changes

## Submitting Changes
1. Fork the repository and create a feature branch.
2. Make your changes with tests or manual verification.
3. Ensure the server starts and pages render via http://localhost:8000/.
4. Verify the extension popup loads each tab and passes the active tab URL.
5. Open a pull request with a clear description of the changes and screenshots/gifs if UI related.

## Issue Reporting
- Provide steps to reproduce, expected vs. actual behavior, and environment details (OS/browser, Python version).

## Security
- Do not commit secrets/keys.
- Do not add analytics or remote code without discussion.

## Roadmap Ideas
- Real OAuth for Google
- Asyncpg-powered persistence
- Job description extraction service
- Company insights and scoring models

Thanks for helping make this project better!