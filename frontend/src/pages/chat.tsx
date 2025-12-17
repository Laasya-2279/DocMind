import ChatBox from "@/components/Chat/ChatBox";

export default function ChatPage() {
  return (
    <main className="min-h-screen bg-gray-100 p-6">
      <h1 className="text-3xl font-bold text-center mb-6">
        PrepMate AI 💬
      </h1>
      <ChatBox />
    </main>
  );
}
