"use client";

import { AlertItem } from "@/entities/alert/types";

export function AlertsTable({ alerts }: { alerts: AlertItem[] }) {
  return (
    <div>
      <h2>Алерты</h2>
      <ul>
        {alerts.map((a) => (
          <li key={a.id}>
            [{a.level}] {a.message}
          </li>
        ))}
      </ul>
    </div>
  );
}