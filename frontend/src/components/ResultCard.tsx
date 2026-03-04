interface ResultCardProps {
  answer: string;
  retrievalTimeMs: number;
  query: string;
}

export default function ResultCard({
  answer,
  retrievalTimeMs,
  query,
}: ResultCardProps) {
  return (
    <div className="w-full max-w-2xl mx-auto bg-white rounded-lg shadow-md p-6 mt-6">
      <div className="flex items-center justify-between mb-3">
        <h3 className="text-sm font-medium text-gray-500">
          Answer for: <span className="text-gray-700 italic">"{query}"</span>
        </h3>
        <span className="text-xs text-gray-400">
          Retrieved in {retrievalTimeMs}ms
        </span>
      </div>
      <p className="text-gray-800 leading-relaxed">{answer}</p>
    </div>
  );
}
