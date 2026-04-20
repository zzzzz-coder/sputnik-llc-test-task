import { apiFetch } from "./client";
import { FileItem } from "@/entities/file/types";

export function getFiles() {
  return apiFetch<FileItem[]>("/files");
}

export async function uploadFile(title: string, file: File) {
  const formData = new FormData();
  formData.append("title", title);
  formData.append("file", file);

  const res = await fetch(`http://localhost:8000/files`, {
    method: "POST",
    body: formData,
  });

  if (!res.ok) {
    throw new Error("Не удалось загрузить файл");
  }

  return res.json();
}