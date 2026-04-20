import { useState } from "react";
import { uploadFile } from "@/shared/api/files.api";

export function useUploadFile(onSuccess: () => void) {
  const [loading, setLoading] = useState(false);

  async function upload(title: string, file: File) {
    setLoading(true);
    try {
      await uploadFile(title, file);
      onSuccess();
    } finally {
      setLoading(false);
    }
  }

  return { upload, loading };
}