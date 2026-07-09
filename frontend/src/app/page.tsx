"use client";

import { useEffect, useState } from "react";

interface Evaluation {
  score: number;
  summary: string;
  reasoning: string;
}

interface Paper {
  id: string;
  title: string;
  authors: string[];
  abstract: string;
  published: string;
  evaluation: Evaluation;
}

export default function Home() {
  const [papers, setPapers] = useState<Paper[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetch("http://localhost:8000/insights")
      .then((res) => {
        if (!res.ok) throw new Error("Failed to fetch insights");
        return res.json();
      })
      .then((data) => {
        setPapers(data.insights || []);
        setLoading(false);
      })
      .catch((err) => {
        setError(err.message);
        setLoading(false);
      });
  }, []);

  if (loading) return <div className="p-8 text-center">Loading insights...</div>;
  if (error) return <div className="p-8 text-red-500 text-center">Error: {error}</div>;

  return (
    <div className="min-h-screen p-8 pb-20 sm:p-20 font-[family-name:var(--font-geist-sans)]">
      <main className="max-w-4xl mx-auto flex flex-col gap-8">
        <h1 className="text-4xl font-bold text-center">Paradigm Shift Detector</h1>
        <p className="text-center text-gray-500 mb-8">
          Daily curated insights across AI, Physics, and Economics.
        </p>

        <div className="flex flex-col gap-6">
          {papers.length === 0 ? (
            <p className="text-center text-gray-400">No insights available yet. Please run the backend ingestion pipeline.</p>
          ) : (
            papers.map((paper) => (
              <div key={paper.id} className="border border-gray-200 rounded-lg p-6 shadow-sm flex flex-col gap-4">
                <div className="flex justify-between items-start gap-4">
                  <h2 className="text-xl font-semibold leading-tight">
                    <a href={paper.id} target="_blank" rel="noopener noreferrer" className="hover:underline">
                      {paper.title}
                    </a>
                  </h2>
                  <div className="flex-shrink-0 bg-blue-100 text-blue-800 text-sm font-bold px-3 py-1 rounded-full">
                    Score: {paper.evaluation.score}/10
                  </div>
                </div>

                <p className="text-sm text-gray-500">By {paper.authors.join(", ")} | {new Date(paper.published).toLocaleDateString()}</p>

                <div className="bg-gray-50 p-4 rounded-md">
                  <h3 className="font-semibold text-gray-700 mb-1">Impact Summary</h3>
                  <p className="text-gray-800">{paper.evaluation.summary}</p>
                </div>

                <div>
                  <h3 className="font-semibold text-gray-700 mb-1">Reasoning</h3>
                  <p className="text-gray-600 text-sm italic">{paper.evaluation.reasoning}</p>
                </div>
              </div>
            ))
          )}
        </div>
      </main>
    </div>
  );
}
