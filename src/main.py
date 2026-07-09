from fastapi import FastAPI, HTTPException
import uvicorn
from ingestion import fetch_arxiv_papers, Paper
from evaluation import evaluate_papers
from pydantic import BaseModel
from typing import List
from database import init_db, get_all_evaluated_papers
from apscheduler.schedulers.background import BackgroundScheduler
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware

def automated_pipeline():
    """Runs the full ingestion and evaluation pipeline."""
    print("Running automated background pipeline...")
    try:
        # Pull latest papers on a specific query
        papers = fetch_arxiv_papers("artificial intelligence", 10)
        # Evaluate them (which persists them to DB)
        evaluate_papers(papers, mock=True)
        print(f"Pipeline completed. Processed {len(papers)} papers.")
    except Exception as e:
        print(f"Pipeline failed: {e}")

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()

    scheduler = BackgroundScheduler()
    # Run everyday at 8:00 AM (for demo purposes we could set it faster, but daily satisfies the README)
    scheduler.add_job(automated_pipeline, 'cron', hour=8, minute=0)
    scheduler.start()

    yield

    scheduler.shutdown()

app = FastAPI(title='Paradigm Shift Detector Prototype', lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class IngestRequest(BaseModel):
    query: str
    max_results: int = 5

@app.get('/')
def read_root():
    return {'message': 'Welcome to Paradigm Shift Detector'}

@app.get('/insights')
def get_insights():
    try:
        insights = get_all_evaluated_papers()
        return {"insights": insights}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post('/ingest')
def ingest(request: IngestRequest):
    try:
        papers = fetch_arxiv_papers(request.query, request.max_results)
        return {"message": f"Successfully ingested {len(papers)} papers.", "papers": papers}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

class EvaluateRequest(BaseModel):
    papers: List[Paper]
    mock: bool = True

@app.post('/evaluate')
def evaluate(request: EvaluateRequest):
    try:
        evaluations = evaluate_papers(request.papers, mock=request.mock)
        return {"message": f"Successfully evaluated {len(evaluations)} papers.", "evaluations": evaluations}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == '__main__':
    uvicorn.run(app, host='0.0.0.0', port=8000)