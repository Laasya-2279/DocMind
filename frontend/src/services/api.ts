// frontend/src/services/api.ts

export async function sendChatMessage(
  question: string,
  mode: "exam" | "interview" | "explore",
  sessionId?: string | null
) {
  const response = await fetch("http://127.0.0.1:8000/api/chat", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      question,
      mode,
      session_id: sessionId ?? null,
    }),
  });

  if (!response.ok) {
    throw new Error("Failed to fetch from backend");
  }

  return response.json();
}
export async function uploadNotes(file: File) {
  const formData = new FormData();
  formData.append("file", file);

  const res = await fetch("http://127.0.0.1:8000/api/upload", {
    method: "POST",
    body: formData,
  });

  if (!res.ok) {
    throw new Error("Upload failed");
  }

  return res.json();
}
