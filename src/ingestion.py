import feedparser
import requests
from pydantic import BaseModel
from typing import List, Optional
import urllib.parse

class Paper(BaseModel):
    id: str
    title: str
    authors: List[str]
    abstract: str
    published: str

def fetch_arxiv_papers(query: str, max_results: int = 5) -> List[Paper]:
    """Fetches papers from the arXiv API based on a search query."""
    base_url = "http://export.arxiv.org/api/query?"
    search_query = urllib.parse.quote(f"all:{query}")
    url = f"{base_url}search_query={search_query}&start=0&max_results={max_results}&sortBy=submittedDate&sortOrder=descending"

    response = requests.get(url)
    if response.status_code != 200:
        raise Exception(f"Failed to fetch from arXiv API. Status code: {response.status_code}")

    feed = feedparser.parse(response.content)
    papers = []

    from database import paper_exists, insert_paper
    for entry in feed.entries:
        if paper_exists(entry.id):
            continue

        authors = [author.name for author in entry.authors]
        paper = Paper(
            id=entry.id,
            title=entry.title.replace('\n', ' ').strip(),
            authors=authors,
            abstract=entry.summary.replace('\n', ' ').strip(),
            published=entry.published
        )
        papers.append(paper)
        insert_paper(paper.model_dump())

    return papers
