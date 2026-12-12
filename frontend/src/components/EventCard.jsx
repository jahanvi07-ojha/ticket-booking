import Poster from "./Poster";
import { POSTERS, canBook, formatDate, hasStarted } from "../utils/events";

export default function EventCard({ event, onBook, onEdit, onDelete }) {
  const label = hasStarted(event) ? "Started" : event.seats === 0 ? "Sold out" : "Book";
  return (
    <article className="w-64 shrink-0 overflow-hidden rounded-md bg-neutral-900 transition duration-300 hover:z-10 hover:scale-105 hover:shadow-2xl">
      <div className={`relative flex h-36 items-end bg-gradient-to-br p-3 ${POSTERS[event.category]}`}>
        <Poster event={event} />
        <h3 className="relative text-xl font-black uppercase">{event.name}</h3>
      </div>
      <div className="space-y-2 p-3 text-sm text-neutral-300">
        <p>{event.venue} · {formatDate(event.starts_at)}</p>
        <p>₹{event.price} · {event.seats} seats left</p>
        <button className="btn w-full" disabled={!canBook(event)} onClick={() => onBook(event)}>{label}</button>
        {onEdit && (
          <div className="flex gap-2">
            <button className="flex-1 rounded bg-neutral-700 py-2" onClick={() => onEdit(event)}>Edit / Seats</button>
            <button className="flex-1 rounded border border-red-600 py-2 text-red-400" onClick={() => onDelete(event)}>Delete</button>
          </div>
        )}
      </div>
    </article>
  );
}
