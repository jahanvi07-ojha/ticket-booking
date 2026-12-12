import { useCallback, useEffect, useState } from "react";
import { eventApi } from "../api/services";

export function useEvents(filters, page) {
  const [data, setData] = useState({ results: [], total: 0, page_size: 12 });
  const [error, setError] = useState("");

  const reload = useCallback(async () => {
    try {
      const to = filters.date_to && `${filters.date_to}T23:59:59`;
      setData(await eventApi.search({ ...filters, date_to: to, page, page_size: 12 }));
      setError("");
    } catch (e) {
      setError(e.message);
    }
  }, [filters, page]);

  useEffect(() => { reload(); }, [reload]);
  return { ...data, error, reload };
}
