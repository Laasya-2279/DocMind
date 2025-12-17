import { useState } from "react";
import { uploadNotes } from "@/services/api";

export default function UploadBox() {
  const [file, setFile] = useState<File | null>(null);
  const [status, setStatus] = useState("");
  const [loading, setLoading] = useState(false);

  async function handleUpload() {
    if (!file) return;

    setLoading(true);
    setStatus("Uploading...");

    try {
      const res = await uploadNotes(file);
      setStatus(`✅ Uploaded: ${res.filename}`);
      setFile(null);
    } catch {
      setStatus("❌ Upload failed");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="max-w-xl mx-auto bg-white shadow rounded p-6">
      <h2 className="text-xl font-bold mb-2">📂 Upload Study Notes</h2>
      <p className="text-sm text-gray-600 mb-4">
        Step 1: Choose a PDF file <br />
        Step 2: Click Upload
      </p>

      {/* File picker */}
      <label className="block cursor-pointer mb-3">
        <input
          type="file"
          accept=".pdf"
          onChange={(e) => setFile(e.target.files?.[0] || null)}
          className="block w-full text-sm text-gray-700
            file:mr-4 file:py-2 file:px-4
            file:rounded file:border-0
            file:text-sm file:font-semibold
            file:bg-blue-50 file:text-blue-700
            hover:file:bg-blue-100
            focus:outline-none"
        />
      </label>

      {/* Selected file */}
      {file && (
        <p className="text-sm text-gray-700 mb-3">
          📄 Selected: <span className="font-medium">{file.name}</span>
        </p>
      )}

      {/* Upload button */}
      <button
        onClick={handleUpload}
        disabled={!file || loading}
        className={`px-4 py-2 rounded text-white ${
          !file || loading
            ? "bg-gray-400 cursor-not-allowed"
            : "bg-blue-600 hover:bg-blue-700"
        }`}
      >
        {loading ? "Uploading..." : "Upload"}
      </button>

      {status && <p className="mt-3">{status}</p>}
    </div>
  );
}
