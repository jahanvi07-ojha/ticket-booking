import { useState } from "react";
import { eventApi } from "../api/services";
import { CATEGORIES } from "../utils/events";
import Modal from "./Modal";

const EMPTY = { code: "", name: "", venue: "", category: "concert", starts_at: "", price: "", seats: "", image_url: "" };
const toLocal = (iso) => {
  const d = new Date(iso);
  return new Date(d - d.getTimezoneOffset() * 60000).toISOString().slice(0, 16);
};

export default function AdminModal({ event, onClose, onDone }) {
  const [form, setForm] = useState(event.id ? { ...EMPTY, ...event, starts_at: toLocal(event.starts_at) } : EMPTY);
  const [extra, setExtra] = useState("");
  const [error, setError] = useState("");

  async function run(action, text) {
    try {
      await action();
      onDone(text);
    } catch (e) {
      setError(e.message);
    }
  }

  const save = (e) => {
    e.preventDefault();
    if (new Date(form.starts_at) <= new Date()) return setError("Choose a future date and time.");
    const body = { ...form, starts_at: new Date(form.starts_at).toISOString() };
    run(() => eventApi.save(event.id, body), `"${form.name}" was ${event.id ? "updated" : "added"}.`);
  };

  return (
    <Modal title={event.id ? "Edit event" : "New event"} onClose={onClose}>
      {error && <p className="text-red-400">{error}</p>}
      <form onSubmit={save} className="space-y-2">
        {Object.keys(EMPTY).map((key) => (
          <label key={key} className="block text-sm capitalize">{key.replace("_", " ")}
            {key === "category" ? (
              <select className="field" value={form[key]} onChange={(e) => setForm({ ...form, [key]: e.target.value })}>
                {CATEGORIES.map((c) => <option key={c}>{c}</option>)}
              </select>
            ) : (
              <input className="field" required={key !== "image_url"} step="any" value={form[key]}
                type={key === "starts_at" ? "datetime-local" : ["price", "seats"].includes(key) ? "number" : "text"}
                onChange={(e) => setForm({ ...form, [key]: e.target.value })} />
            )}
          </label>
        ))}
        <button className="btn w-full">Save</button>
      </form>
      {event.id && (
        <div className="flex gap-2">
          <input className="field" type="number" min="1" placeholder="Seats to add" value={extra} onChange={(e) => setExtra(e.target.value)} />
          <button className="btn" onClick={() => run(() => eventApi.addSeats(event.id, Number(extra)), `${extra} seats added to "${event.name}".`)}>Add</button>
        </div>
      )}
    </Modal>
  );
}
