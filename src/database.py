import sqlite3
import json
from typing import Dict, Any, List

DB_PATH = "paradigm_shift.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create papers table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS papers (
            id TEXT PRIMARY KEY,
            title TEXT,
            authors TEXT,
            abstract TEXT,
            published TEXT
        )
    ''')

    # Create evaluations table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS evaluations (
            paper_id TEXT PRIMARY KEY,
            score INTEGER,
            summary TEXT,
            reasoning TEXT,
            FOREIGN KEY (paper_id) REFERENCES papers (id)
        )
    ''')

    conn.commit()
    conn.close()

def paper_exists(paper_id: str) -> bool:
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT 1 FROM papers WHERE id = ?', (paper_id,))
    exists = cursor.fetchone() is not None
    conn.close()
    return exists

def insert_paper(paper_dict: Dict[str, Any]):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Ensure authors are serialized as JSON string
    authors_json = json.dumps(paper_dict.get('authors', []))

    cursor.execute('''
        INSERT OR IGNORE INTO papers (id, title, authors, abstract, published)
        VALUES (?, ?, ?, ?, ?)
    ''', (
        paper_dict['id'],
        paper_dict['title'],
        authors_json,
        paper_dict['abstract'],
        paper_dict['published']
    ))

    conn.commit()
    conn.close()

def insert_evaluation(paper_id: str, evaluation_dict: Dict[str, Any]):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('''
        INSERT OR REPLACE INTO evaluations (paper_id, score, summary, reasoning)
        VALUES (?, ?, ?, ?)
    ''', (
        paper_id,
        evaluation_dict['score'],
        evaluation_dict['summary'],
        evaluation_dict['reasoning']
    ))

    conn.commit()
    conn.close()

def get_all_evaluated_papers() -> List[Dict[str, Any]]:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute('''
        SELECT p.id, p.title, p.authors, p.abstract, p.published,
               e.score, e.summary, e.reasoning
        FROM papers p
        JOIN evaluations e ON p.id = e.paper_id
        ORDER BY e.score DESC
    ''')

    rows = cursor.fetchall()
    conn.close()

    results = []
    for row in rows:
        results.append({
            "id": row['id'],
            "title": row['title'],
            "authors": json.loads(row['authors']),
            "abstract": row['abstract'],
            "published": row['published'],
            "evaluation": {
                "score": row['score'],
                "summary": row['summary'],
                "reasoning": row['reasoning']
            }
        })
    return results
