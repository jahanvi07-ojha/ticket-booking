import { useState } from "react";
import { eventApi } from "../api/services";
import { canBook, formatDate } from "../utils/events";
import Modal from "./Modal";

export default function BookingModal({ event, onClose, onDone }) {
  const [tickets, setTickets] = useState(1);
  const [error, setError] = useState("");

  async function book() {
    try {
      await eventApi.book(event.id, Number(tickets));
      onDone(`Booked ${tickets} ticket(s) for ${event.name}`);
    } catch (e) {
      setError(e.message);
    }
  }

  return (
    <Modal title={event.name} onClose={onClose}>
      <p className="text-neutral-400">{event.venue} · {formatDate(event.starts_at)} · {event.code}</p>
      <label className="block">Tickets
        <input className="field" type="number" min="1" max={event.seats} value={tickets} onChange={(e) => setTickets(e.target.value)} />
      </label>
      <p>Total: ₹{(event.price * tickets).toFixed(2)}</p>
      {error && <p className="text-red-400">{error}</p>}
      <button className="btn w-full" disabled={!canBook(event)} onClick={book}>Confirm booking</button>
    </Modal>
  );
}
