import { useEffect, useState } from "react";
import { FileItem } from "@/entities/file/types";
import { getFiles } from "@/shared/api/files.api";

export function useFiles() {
  const [files, setFiles] = useState<FileItem[]>([]);
  const [loading, setLoading] = useState(true);

  async function load() {
    setLoading(true);
    try {
      const data = await getFiles();
      setFiles(data);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    void load();
  }, []);

  return { files, loading, reload: load };
}