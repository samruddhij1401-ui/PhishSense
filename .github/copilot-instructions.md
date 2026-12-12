
# PhishSense Project Instructions

## Project Overview
PhishSense is a cybersecurity awareness and suspicious-message analysis web application.

## Existing Technology Stack
- Frontend: HTML, CSS and JavaScript.
- Backend: Python and Flask.
- Database: SQLite (planned).
- Version Control: Git and GitHub.

## Project Architecture
- app/__init__.py: Creates the Flask application.
- app/routes/: Contains Flask routes and API endpoints.
- app/services/: Contains message analysis logic.
- app/templates/: Contains HTML templates.
- app/static/css/: Contains CSS files.
- app/static/js/: Contains JavaScript files.
- run.py: Starts the Flask application.

## Frontend Rules
- Use HTML, CSS and vanilla JavaScript.
- Do not convert the project to React.
- Keep HTML, CSS and JavaScript in their designated folders.
- Create responsive and accessible interfaces.
- Keep the design professional and suitable for a cybersecurity application.

## Backend Integration Rules
- Use Flask as the backend.
- The message analysis endpoint will be POST /api/analyze.
- Send JSON containing a "message" field.
- Follow the agreed JSON response structure:
  status, risk_level, indicators and explanation.
- Use fetch() in JavaScript to communicate with Flask.
- Handle loading states and API errors.
- Never invent API endpoints or change field names without planning first.

## Development Rules
- Inspect existing files before modifying them.
- Avoid unnecessary changes to working code.
- Explain important changes.
- Keep frontend and backend compatible.
- Test changes before considering a feature complete.
- Never claim that a feature works without testing it.
