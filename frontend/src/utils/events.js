export const CATEGORIES = ["concert", "conference", "sports", "theatre"];
export const hasStarted = (item) => new Date(item.starts_at) <= new Date();
export const canBook = (event) => event.seats > 0 && !hasStarted(event);
export const formatDate = (value) =>
  new Date(value).toLocaleString("en-IN", { dateStyle: "medium", timeStyle: "short" });
export const POSTERS = {
  concert: "from-red-700 to-purple-950",
  conference: "from-sky-700 to-slate-950",
  sports: "from-emerald-600 to-neutral-950",
  theatre: "from-amber-600 to-rose-950",
};
