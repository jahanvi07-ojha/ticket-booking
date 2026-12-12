import { useEffect } from "react";

const STYLES = {
  success: { icon: "✓", title: "Success", color: "border-green-500 text-green-400" },
  error: { icon: "✕", title: "Something went wrong", color: "border-red-600 text-red-400" },
};

export default function Toast({ notice, onClose }) {
  useEffect(() => {
    if (!notice) return;
    const timer = setTimeout(onClose, 4000);
    return () => clearTimeout(timer);
  }, [notice]);

  if (!notice) return null;
  const { icon, title, color } = STYLES[notice.type];

  return (
    <div role="status" className={`toast fixed right-4 top-20 z-[60] flex w-80 gap-3 rounded-lg border-l-4 bg-neutral-900 p-4 shadow-2xl ${color}`}>
      <span className="text-2xl font-bold">{icon}</span>
      <div className="flex-1">
        <p className="font-bold">{title}</p>
        <p className="text-sm text-neutral-300">{notice.text}</p>
      </div>
      <button onClick={onClose} aria-label="Close" className="self-start text-neutral-500">✕</button>
    </div>
  );
}