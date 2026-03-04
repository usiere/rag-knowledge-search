import { SourceDocument } from "../api/search";

interface SourceListProps {
  sources: SourceDocument[];
}

export default function SourceList({ sources }: SourceListProps) {
  if (sources.length === 0) return null;

  return (
    <div className="w-full max-w-2xl mx-auto mt-4">
      <h3 className="text-sm font-medium text-gray-500 mb-3">
        Sources ({sources.length})
      </h3>
      <div className="space-y-3">
        {sources.map((source, index) => (
          <div
            key={index}
            className="bg-gray-50 rounded-lg p-4 border border-gray-200"
          >
            <div className="flex items-center justify-between mb-2">
              <h4 className="text-sm font-semibold text-gray-700">
                {source.title}
              </h4>
              <span className="text-xs bg-blue-100 text-blue-700 px-2 py-0.5 rounded-full">
                {(source.score * 100).toFixed(0)}% match
              </span>
            </div>
            <p className="text-sm text-gray-600 line-clamp-3">{source.chunk}</p>
            {source.metadata.authors && (
              <p className="text-xs text-gray-400 mt-2">
                {source.metadata.authors} · {source.metadata.year}
              </p>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
