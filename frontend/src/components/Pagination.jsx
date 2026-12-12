export default function Pagination({ page, pages, onChange }) {
  return (
    <nav className="flex items-center justify-center gap-4 py-6">
      <button className="btn" disabled={page <= 1} onClick={() => onChange(page - 1)}>Previous</button>
      <span>Page {page} of {pages}</span>
      <button className="btn" disabled={page >= pages} onClick={() => onChange(page + 1)}>Next</button>
    </nav>
  );
}
