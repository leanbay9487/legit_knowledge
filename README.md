# Paradigm Shift Detector

This repository contains the codebase and development plan for the "Paradigm Shift Detector". 
The goal of this project is to build a tool that pulls the latest knowledge updates in AI, Physics, and Economics, specifically targeting high-signal information that could change our understanding of the world.

## Development Plan

We will build this tool iteratively. We start with a lightweight Python script for immediate value and experimentation, eventually scaling into a full-fledged web application.

### Phase 1: Lightweight Script (CLI)
The focus of this phase is data ingestion and LLM-powered evaluation.

*   **Ingestion:** Develop a Python script to programmatically pull data daily. 
    *   *Data Sources:* arXiv API (AI/Physics), OpenAlex, or targeted high-signal RSS feeds (Economics/Nature/Science).
*   **Evaluation:** Integrate an LLM (e.g., Gemini, OpenAI, Claude) to act as a noise filter.
    *   *Prompting:* The LLM reads abstracts and scores them (1-10) based on potential paradigm-shifting impact.
    *   *Summarization:* For high-scoring items, the LLM generates a concise, jargon-free summary explaining *why* it matters.
*   **Delivery:** Output the curated insights to the terminal or save them as a local Markdown file for easy reading.

### Phase 2: Persistence & Automation
The focus of this phase is making the tool run reliably in the background without redundant processing.

*   **Storage:** Implement a local, lightweight database (SQLite) or a structured JSON logging system. This ensures we don't process or evaluate the same paper/article twice.
*   **Automation:** Set up a simple cron job or a basic script runner to execute the data pipeline automatically every morning.

### Phase 3: Web Application
The focus of this phase is improving the user experience and interface.

*   **Backend:** Wrap the Python script logic into a robust API using a framework like FastAPI or Flask.
*   **Frontend:** Build a modern, visually striking web dashboard using Next.js/React.
    *   *Features:* Allow the user to log in, view daily/weekly insights, filter by category (AI, Physics, Economics), and search past breakthroughs.

## Getting Started (Coming Soon)
*Instructions for running the Phase 1 script will be added here once development begins.*
