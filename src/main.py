from fastapi import FastAPI, HTTPException
import uvicorn
from ingestion import fetch_arxiv_papers, Paper
from evaluation import evaluate_papers
from pydantic import BaseModel
from typing import List

app = FastAPI(title='Paradigm Shift Detector Prototype')

class IngestRequest(BaseModel):
    query: str
    max_results: int = 5

@app.get('/')
def read_root():
    return {'message': 'Welcome to Paradigm Shift Detector'}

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