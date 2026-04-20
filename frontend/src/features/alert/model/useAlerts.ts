import { useEffect, useState } from "react";
import { AlertItem } from "@/entities/alert/types";
import { getAlerts } from "@/shared/api/alerts.api";

export function useAlerts() {
  const [alerts, setAlerts] = useState<AlertItem[]>([]);
  const [loading, setLoading] = useState(true);

  async function load() {
    setLoading(true);
    try {
      const data = await getAlerts();
      setAlerts(data);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    void load();
  }, []);

  return { alerts, loading, reload: load };
}