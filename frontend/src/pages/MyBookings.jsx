import { useEffect, useState } from "react";
import { bookingApi } from "../api/services";
import BookingRow from "../components/BookingRow";

export default function MyBookings() {
  const [bookings, setBookings] = useState([]);
  const [error, setError] = useState("");

  const load = () => bookingApi.mine().then((d) => setBookings(d.results)).catch((e) => setError(e.message));
  useEffect(() => { load(); }, []);

  const cancel = (id, tickets) => {
    setError("");
    bookingApi.cancel(id, tickets).then(load).catch((e) => setError(e.message));
  };

  return (
    <main className="mx-auto max-w-3xl space-y-3 p-6 pt-24">
      <h1 className="text-3xl font-bold">My Bookings</h1>
      {error && <p className="text-red-400">{error}</p>}
      {bookings.length === 0 && <p className="text-neutral-400">No bookings yet.</p>}
      {bookings.map((b) => <BookingRow key={`${b.id}-${b.tickets}`} booking={b} onCancel={cancel} />)}
    </main>
  );
}
