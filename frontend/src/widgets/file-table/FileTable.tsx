"use client";

import { FileItem } from "@/entities/file/types";

export function FileTable({ files }: { files: FileItem[] }) {
  return (
    <div>
      <h2>Файлы</h2>
      <ul>
        {files.map((f) => (
          <li key={f.id}>
            {f.title} ({f.original_name})
          </li>
        ))}
      </ul>
    </div>
  );
}