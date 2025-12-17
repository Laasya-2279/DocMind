import { useState } from "react";
import MessageBubble from "@/components/Chat/MessageBubble";
import { sendChatMessage } from "@/services/api";

type Message = {
  role: "user" | "assistant";
  text: string;
  sources?: string[];
};

type Mode = "exam" | "interview" | "explore";
export default function ChatBox() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [sessionId, setSessionId] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [mode, setMode] = useState<Mode>("exam");
  async function handleSend() {
    if (!input.trim() || loading) return;
    const question = input;
    setMessages((prev) => [
      ...prev,
      { role: "user", text: question },
    ]);
    setInput("");
    setLoading(true);
    try {
      const res = await sendChatMessage(question, mode, sessionId);
      setSessionId(res.session_id);
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          text: res.answer,
          sources: res.sources,
        },
      ]);
    } catch {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          text: "⚠️ Failed to get response from backend",
        },
      ]);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="max-w-3xl mx-auto bg-white rounded-xl shadow p-4">
      {/* Mode Toggle */}
      <div className="flex justify-center gap-2 mb-4 flex-wrap">
        <button
          onClick={() => setMode("exam")}
          className={`px-4 py-1 rounded-full text-sm ${
            mode === "exam"
              ? "bg-blue-600 text-white"
              : "bg-gray-200 text-gray-700"
          }`}
        >
          🎓 Exam
        </button>

        <button
          onClick={() => setMode("interview")}
          className={`px-4 py-1 rounded-full text-sm ${
            mode === "interview"
              ? "bg-blue-600 text-white"
              : "bg-gray-200 text-gray-700"
          }`}
        >
          💼 Interview
        </button>

        <button
          onClick={() => setMode("explore")}
          className={`px-4 py-1 rounded-full text-sm ${
            mode === "explore"
              ? "bg-blue-600 text-white"
              : "bg-gray-200 text-gray-700"
          }`}
        >
          🔍 Explore
        </button>
      </div>

      {/* Chat messages */}
      <div className="h-[400px] overflow-y-auto mb-4">
        {messages.map((msg, idx) => (
          <MessageBubble
            key={idx}
            role={msg.role}
            text={msg.text}
            sources={msg.sources}
          />
        ))}
      </div>

      {/* Input */}
      <div className="flex gap-2">
        <input
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder={`Ask a question (${mode} mode)...`}
          className="flex-1 border rounded px-3 py-2"
          onKeyDown={(e) => e.key === "Enter" && handleSend()}
        />
        <button
          onClick={handleSend}
          disabled={loading}
          className="bg-blue-600 text-white px-4 py-2 rounded"
        >
          {loading ? "..." : "Send"}
        </button>
      </div>
    </div>
  );
}
