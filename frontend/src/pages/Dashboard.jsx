import { useState } from "react";
import AdminModal from "../components/AdminModal";
import BookingModal from "../components/BookingModal";
import EventCard from "../components/EventCard";
import Pagination from "../components/Pagination";
import Poster from "../components/Poster";
import { eventApi } from "../api/services";
import { useAuth } from "../context/AuthContext";
import { useEvents } from "../hooks/useEvents";
import { CATEGORIES, POSTERS, canBook, formatDate } from "../utils/events";
import Toast from "../components/Toast";

const FILTERS = { name: "", venue: "", category: "", date_from: "", date_to: "", min_price: "", max_price: "" };

export default function Dashboard() {
  const isAdmin = useAuth().role === "admin";
  const [filters, setFilters] = useState(FILTERS);
  const [page, setPage] = useState(1);
  const [booking, setBooking] = useState(null);
  const [editing, setEditing] = useState(null);
  const [notice, setNotice] = useState("");
  const { results, total, page_size, error, reload } = useEvents(filters, page);
  const featured = results.find(canBook);

  const change = (key, value) => { setFilters({ ...filters, [key]: value }); setPage(1); };
  const done = (text, type = "success") => {
    setBooking(null); setEditing(null); setNotice({ text, type }); reload();
  };

  async function remove(event) {
    if (!window.confirm(`Delete ${event.name}?`)) return;
    try {
      await eventApi.remove(event.id);
      done(`Deleted ${event.name}`);
    } catch (e) {
        done(e.message, "error");
    }
  }

  return (
    <>
      {featured && (
        <header className="relative h-[85vh]">
          <Poster event={featured} />
          <span className="absolute inset-0 bg-gradient-to-r from-black/80 to-transparent" />
          <div className="relative flex h-full max-w-2xl flex-col justify-end gap-4 p-8 pb-16">
            <h1 className="text-5xl font-black uppercase drop-shadow-lg md:text-7xl">{featured.name}</h1>
            <p className="text-lg">{featured.venue} · {formatDate(featured.starts_at)}</p>
            <button className="w-44 rounded bg-white py-3 font-bold text-black hover:bg-white/80"
              onClick={() => setBooking(featured)}>▶ Book now</button>
          </div>
        </header>
      )}
      <section className={`grid gap-2 px-6 pb-6 sm:grid-cols-2 lg:grid-cols-4 ${featured ? "" : "pt-24"}`}>
        {Object.keys(FILTERS).map((key) => key === "category" ? (
          <select key={key} className="field" aria-label="category" value={filters[key]} onChange={(e) => change(key, e.target.value)}>
            <option value="">All categories</option>
            {CATEGORIES.map((c) => <option key={c}>{c}</option>)}
          </select>
        ) : (
          <label key={key} className="text-xs text-neutral-400">{key.replace("_", " ")}
            <input className="field" type={key.startsWith("date") ? "date" : key.endsWith("price") ? "number" : "search"}
              value={filters[key]} onChange={(e) => change(key, e.target.value)} />
          </label>
        ))}
        {isAdmin && <button className="btn" onClick={() => setEditing({})}>+ Add event</button>}
      </section>
      <Toast notice={notice} onClose={() => setNotice(null)} />
      {error && <p className="px-6 text-red-400">{error}</p>}
      {!error && total === 0 && <p className="px-6 text-neutral-400">No upcoming events found.</p>}
      {CATEGORIES.map((category) => {
        const row = results.filter((e) => e.category === category);
        return row.length > 0 && (
          <section key={category} className="px-6">
            <h2 className="text-xl font-bold capitalize">{category}</h2>
            <div className="flex gap-3 overflow-x-auto p-3">
              {row.map((e) => <EventCard key={e.id} event={e} onBook={setBooking}
                onEdit={isAdmin ? setEditing : undefined} onDelete={remove} />)}
            </div>
          </section>
        );
      })}
      <Pagination page={page} pages={Math.max(1, Math.ceil(total / page_size))} onChange={setPage} />
      {booking && <BookingModal event={booking} onClose={() => setBooking(null)} onDone={done} />}
      {editing && <AdminModal event={editing} onClose={() => setEditing(null)} onDone={done} />}
    </>
  );
}
