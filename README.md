# Paradigm Shift Detector

This repository contains the codebase and development plan for the "Paradigm Shift Detector". 
The goal of this project is to build a tool that pulls the latest knowledge updates in AI, Physics, and Economics, specifically targeting high-signal information that could change our understanding of the world.

## Development Plan

We will build this tool iteratively. We start with a lightweight Python script for immediate value and experimentation, eventually scaling into a full-fledged web application.

### Phase 1: Lightweight Script (CLI)
The focus of this phase is data ingestion and LLM-powered evaluation.

*   **Ingestion:** Develop a Python script to programmatically pull data daily. 
    *   *Data Sources:* arXiv API (AI/Physics), OpenAlex, or targeted high-signal RSS feeds (Economics/Nature/Science).
    *   *Sub-tasks:*
        *   Write a function to query the arXiv API with specific keywords (e.g., "artificial intelligence", "quantum").
        *   Parse the XML/JSON responses into a structured format (e.g., a list of dictionaries containing title, authors, abstract, and URL).
        *   Implement error handling for network timeouts or API limits.
*   **Evaluation:** Integrate an LLM (e.g., Gemini, OpenAI, Claude) to act as a noise filter.
    *   *Prompting:* The LLM reads abstracts and scores them (1-10) based on potential paradigm-shifting impact.
    *   *Summarization:* For high-scoring items, the LLM generates a concise, jargon-free summary explaining *why* it matters.
    *   *Sub-tasks:*
        *   Set up the SDK for the chosen LLM (e.g., `google-generativeai` for Gemini).
        *   Design a robust prompt template that asks the LLM to output a JSON string containing the score and summary.
        *   Write a function that iterates through the parsed papers, calls the LLM, and parses the returned JSON.
*   **Delivery:** Output the curated insights to the terminal or save them as a local Markdown file for easy reading.

### Data Structures

#### arXiv API Data
When pulling from arXiv, the structured format should look like this:
```json
{
  "id": "http://arxiv.org/abs/2101.12345",
  "title": "Title of the Paper",
  "authors": ["Author One", "Author Two"],
  "abstract": "The abstract text goes here...",
  "published": "2021-01-01T12:00:00Z"
}
```

#### LLM Evaluation Output
The LLM should be prompted to return a JSON object like this:
```json
{
  "score": 8,
  "summary": "This paper introduces a novel approach to X, which could fundamentally change Y because of Z.",
  "reasoning": "The methodology is sound and addresses a long-standing bottleneck in the field."
}
```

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
