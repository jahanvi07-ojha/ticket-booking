import { useState } from "react";
import { formatDate, hasStarted } from "../utils/events";

export default function BookingRow({ booking: b, onCancel }) {
  const [count, setCount] = useState(b.tickets);
  const canCancel = b.can_cancel ?? (b.status === "confirmed" && !hasStarted(b));

  return (
    <article className="flex flex-wrap items-center justify-between gap-4 rounded-md bg-neutral-900 p-4">
      <div>
        <h2 className="font-bold">{b.event_name}</h2>
        <p className="text-sm text-neutral-400">{formatDate(b.starts_at)} · {b.tickets} ticket(s) · ₹{b.total_price} · {b.status}</p>
        <p className="text-xs text-neutral-500">Booked {formatDate(b.booked_at)}</p>
      </div>
      {canCancel && (
        <div className="flex gap-2">
          <input aria-label="Tickets to cancel" className="field !w-20" type="number" min="1" max={b.tickets}
            value={count} onChange={(e) => setCount(e.target.value)} />
          <button className="btn" onClick={() => onCancel(b.id, Number(count))}>Cancel</button>
        </div>
      )}
    </article>
  );
}