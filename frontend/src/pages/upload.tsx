import UploadBox from "@/components/Upload/UploadBox";

export default function UploadPage() {
  return (
    <main className="min-h-screen bg-gray-100 p-6">
      <h1 className="text-3xl font-bold text-center mb-6">
        PrepMate AI — Upload Notes 📘
      </h1>

      <UploadBox />
    </main>
  );
}
