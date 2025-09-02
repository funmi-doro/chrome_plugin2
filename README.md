# MyLane Job Assistant (Chrome Extension + FastAPI Backend)

A Chrome extension that gives job seekers actionable tools while browsing companies and job listings. It pairs a Manifest V3 extension with a FastAPI backend that renders all UI via Jinja templates, uses HTMX for interactions, and returns mock data (no database).

## Features
- Login page with mock Google and email auth
- User Settings page (mock save)
- Company Profile: given the active tab URL, shows cultural fit signals and company context (mock)
- Job Profile: on pages with job descriptions, shows extracted metadata and a match summary (mock)
- Shared layout: header with company logo and footer with action buttons (Save, Apply, Follow)
- Layout constraints: panel is at most 30% of viewport width and 50% of viewport height
- Backend generates all HTML via Jinja; JavaScript is only used to trigger events (HTMX on pages, minimal JS in the extension popup)
- No database dependency; all routes return mock data

## Tech Stack
- Backend: FastAPI, Jinja2, HTMX, Tailwind (CDN)
- Extension: Chrome Manifest V3 (popup with tabs + iframe)
- Packaging: requirements.txt
- Note: asyncpg is declared conditionally but not used yet (no DB). On Python 3.13 it will be skipped automatically.

## Project Structure
```
/extension        # Chrome extension (MV3) popup and assets
/app              # FastAPI application
/templates        # Jinja templates
/static           # Static assets (SVG logo)
requirements.txt  # Python dependencies
```

## Prerequisites
- Python 3.11+ (3.13 works; asyncpg is skipped there)
- Google Chrome (or Chromium-based browser supporting MV3)
- macOS/Linux/Windows supported

## Setup and Run (Backend)
1. Create and activate a virtual environment
   - macOS/Linux:
     - python3 -m venv .venv
     - source .venv/bin/activate
   - Windows (PowerShell):
     - py -3 -m venv .venv
     - .venv\Scripts\Activate.ps1
2. Install dependencies
   - pip install -r requirements.txt
3. Start the dev server
   - uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
4. Open the app in your browser
   - http://localhost:8000/

Notes
- Do not deploy to Vercel (per requirements).
- If you change the backend port or host, update BACKEND in extension/popup.js.

## Load the Chrome Extension (MV3)
1. Navigate to chrome://extensions
2. Enable “Developer mode” (top right)
3. Click “Load unpacked” and select the extension directory:
   - /Users/funmi/Documents/mylane_code/chrome_plugin2/extension
4. Pin the extension and click its icon to open the popup.

## Using the Extension
- The popup has tabs for Login, Settings, Company, and Job.
- It loads backend pages inside an iframe and passes the active tab URL to Company/Job pages via the `url` query parameter.
- The backend renders all content and returns mock data. HTMX enables server-driven interactions (e.g., Save, Apply, Follow).

## Backend Routes (All return mock data)
- GET /
- GET /login
- POST /login/google
- POST /login/email
- GET /settings
- POST /settings/save
- GET /company-profile?url=<active_tab_url>
- GET /job-profile?url=<active_tab_url>
- POST /action/apply
- POST /action/save
- POST /action/follow-company

## Design Constraints Satisfied
- All pages are Jinja-rendered on the server.
- JavaScript is only used for event triggers (HTMX and minimal popup JS).
- The panel UI is contained to 30% width and 50% height maximum.
- No database dependency; everything is mock for now.

## Configuration
- extension/popup.js: set `const BACKEND = 'http://localhost:8000';` to match your backend URL.
- Tailwind is included via CDN in templates/base.html.
- Type checker: pyrightconfig.json points to .venv and suppresses missing-import noise for third-party packages.

## Future Work
- Replace mock endpoints with real services and asyncpg-backed persistence.
- Implement real OAuth for Google sign-in.
- Add robust extraction of job metadata and company signals.

## License
- Add your preferred license here.