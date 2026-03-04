import { useState } from "react";
import SearchBar from "./components/SearchBar";
import ResultCard from "./components/ResultCard";
import SourceList from "./components/SourceList";
import { searchDocuments, SearchResponse } from "./api/search";

export default function App() {
  const [result, setResult] = useState<SearchResponse | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleSearch = async (query: string) => {
    setIsLoading(true);
    setError(null);

    try {
      const response = await searchDocuments(query);
      setResult(response);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Search failed");
      setResult(null);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-100 py-12 px-4">
      <div className="max-w-3xl mx-auto">
        <div className="text-center mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">
            RAG Knowledge Search
          </h1>
          <p className="text-gray-500">
            Ask questions about research publications. Answers are grounded in
            source documents with citations.
          </p>
        </div>

        <SearchBar onSearch={handleSearch} isLoading={isLoading} />

        {error && (
          <div className="w-full max-w-2xl mx-auto mt-4 p-4 bg-red-50 border border-red-200 rounded-lg text-red-700 text-sm">
            {error}
          </div>
        )}

        {result && (
          <>
            <ResultCard
              answer={result.answer}
              retrievalTimeMs={result.retrieval_time_ms}
              query={result.query}
            />
            <SourceList sources={result.sources} />
          </>
        )}
      </div>
    </div>
  );
}
