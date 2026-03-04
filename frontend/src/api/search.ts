const API_BASE = import.meta.env.VITE_API_URL || "http://localhost:8000";

export interface SourceDocument {
  title: string;
  chunk: string;
  score: number;
  metadata: Record<string, string>;
}

export interface SearchResponse {
  answer: string;
  sources: SourceDocument[];
  query: string;
  retrieval_time_ms: number;
}

export async function searchDocuments(
  query: string,
  topK: number = 5
): Promise<SearchResponse> {
  const response = await fetch(`${API_BASE}/api/search`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ query, top_k: topK }),
  });

  if (!response.ok) {
    throw new Error(`Search failed: ${response.statusText}`);
  }

  return response.json();
}

export async function getHealth() {
  const response = await fetch(`${API_BASE}/api/health`);
  return response.json();
}
