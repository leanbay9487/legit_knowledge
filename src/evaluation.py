import json
from typing import Dict, Any, List
from ingestion import Paper
import random

def evaluate_paper_mock(paper: Paper) -> Dict[str, Any]:
    """Mocks the LLM evaluation for a given paper."""
    score = random.randint(1, 10)

    return {
        "score": score,
        "summary": f"This paper discusses {paper.title}. If proven true, it could change assumptions in the field.",
        "reasoning": "The mock evaluator assigned a random score based on the premise of the abstract."
    }

from database import insert_evaluation

def evaluate_papers(papers: List[Paper], mock: bool = True) -> List[Dict[str, Any]]:
    """Evaluates a list of papers."""
    results = []
    for paper in papers:
        if mock:
            eval_result = evaluate_paper_mock(paper)
        else:
            # TODO: Implement actual LLM call (e.g. via google-generativeai)
            eval_result = {"error": "Real LLM integration not yet implemented."}

        # Only persist to database if it's a valid evaluation format
        if "score" in eval_result:
            insert_evaluation(paper.id, eval_result)

        results.append({
            "paper_id": paper.id,
            "title": paper.title,
            "evaluation": eval_result
        })
    return results
