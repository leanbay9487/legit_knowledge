# Continuity and Decisions

This file tracks technical decisions and project context across sessions.

## Prototype Phase 1 Decisions
*   **Web Framework:** Decided to build the Phase 1 script directly into a basic FastAPI structure to make the transition to Phase 3 easier down the line. It serves as both a script (when run directly) and a simple API.
*   **Endpoints:** We need an endpoint for ingestion (`/ingest`) and one for evaluation (`/evaluate`).
*   **LLM Mocking:** We will implement a mock evaluation mode so the API can be tested locally without requiring real LLM API keys immediately.

## Tooling Decisions
*   **fastapi_builder.py:** Created a custom tool in `/home/jules/self_created_tools` to rapidly generate standard FastAPI boilerplates for this and future projects.
*   **Dependencies:** Added `requests`, `feedparser`, `pydantic`, `fastapi`, and `uvicorn` as core dependencies for the Phase 1 prototype.

## Phase 2 & 3 Decisions
*   **Storage (Phase 2):** Opted for a local `sqlite3` database to handle simple deduplication (`papers` table) and store evaluations (`evaluations` table) mapping directly to `src/database.py`.
*   **Automation (Phase 2):** Used `apscheduler` embedded directly within FastAPI's lifespan events to trigger a daily background job (`automated_pipeline()`), removing the need for an external cron container.
*   **Frontend (Phase 3):** Standardized on Next.js 14+ (App Router) using `npx create-next-app`. Built a unified client-side dashboard in `frontend/src/app/page.tsx` that fetches `http://localhost:8000/insights`. Implemented `CORSMiddleware` on FastAPI to bridge the stack.
