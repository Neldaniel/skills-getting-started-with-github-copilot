# Repository instructions

## Project structure

- `src/app.py` contains the FastAPI application and the in-memory activity data.
- `src/static/` contains the plain HTML, CSS, and JavaScript frontend served by the API.
- `.github/steps/` and `.github/workflows/` define the staged GitHub Skills exercise. Step files are lesson content; they may describe changes learners are expected to make later, not behavior that is already implemented.

## Working in this repository

- Keep changes focused and follow the existing lightweight stack: FastAPI for the backend and browser-native JavaScript, HTML, and CSS for the frontend. Avoid adding frameworks or dependencies without a task-specific need.
- Preserve the current API and data shape unless the request calls for a behavior change. Activity names are dictionary keys; each activity has a description, schedule, participant limit, and participant email list.
- Activity data is intentionally in memory and resets when the server restarts. Do not add persistence or change this assumption unless requested.
- Keep the website's API calls, rendered activity information, and signup behavior consistent when changing either side of the frontend/backend boundary.
- Treat lesson text, screenshots, and workflow configuration as part of the exercise experience. Update them only when the requested code change makes them inaccurate; do not implement features just because a later lesson describes them.
- Follow nearby formatting and naming conventions. Prefer small, readable changes over introducing abstractions for this simple application.

## Running and testing

- The VS Code launch configuration runs the app as `uvicorn src.app:app --reload --reload-include 'src/static/*'`. The site is served on port 8000, and the API's interactive documentation is at `/docs`.
- There are currently no test files. For behavior changes, add focused tests in a `tests/` directory and run them with `pytest`; keep dependencies in `requirements.txt` accurate when adding test or runtime packages.
- For frontend changes, verify the affected flow in the browser as well as running relevant tests.
