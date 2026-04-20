import { apiFetch } from "./client";
import { AlertItem } from "@/entities/alert/types";

export function getAlerts() {
  return apiFetch<AlertItem[]>("/alerts");
}