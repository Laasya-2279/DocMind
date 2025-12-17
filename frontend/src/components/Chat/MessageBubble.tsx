import ReactMarkdown from "react-markdown";

type Props = {
  role: "user" | "assistant";
  text: string;
  sources?: string[];
};

function extractPageNumbers(sources: string[] = []) {
  const pages = sources
    .map((src) => {
      const match = src.match(/Page\s*(\d+)/i);
      return match ? match[1] : null;
    })
    .filter(Boolean);

  return Array.from(new Set(pages));
}

export default function MessageBubble({ role, text, sources }: Props) {
  const isUser = role === "user";
  const pages = extractPageNumbers(sources);

  return (
    <div className={`flex ${isUser ? "justify-end" : "justify-start"} mb-4`}>
      <div
        className={`px-4 py-2 rounded-lg max-w-[75%] ${
          isUser ? "bg-blue-600 text-white" : "bg-gray-200 text-black"
        }`}
      >
        {/* User message */}
        {isUser && <div>{text}</div>}

        {/* Assistant message with Markdown */}
        {!isUser && (
          <div className="prose prose-sm max-w-none">
            <ReactMarkdown>{text}</ReactMarkdown>
          </div>
        )}

        {/* Sources */}
        {!isUser && pages.length > 0 && (
          <div className="mt-2 text-sm text-gray-600">
            📄 Sources: Page {pages.join(", Page ")}
          </div>
        )}
      </div>
    </div>
  );
}
