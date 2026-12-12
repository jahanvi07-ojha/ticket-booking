import { useState } from "react";
import { useAuth } from "./context/AuthContext";
import AuthPage from "./pages/AuthPage";
import Dashboard from "./pages/Dashboard";
import MyBookings from "./pages/MyBookings";

export default function App() {
  const { role, logout } = useAuth();
  const [view, setView] = useState("home");
  if (!role) return <AuthPage />;
  return (
    <>
        <nav className="fixed inset-x-0 top-0 z-40 flex items-center gap-6 bg-gradient-to-b from-black to-black/40 px-6 py-4">
        <span className="text-2xl font-black text-red-600">TICKETBOX</span>
        <button onClick={() => setView("home")}>Home</button>
        <button onClick={() => setView("bookings")}>My Bookings</button>
        <button className="ml-auto" onClick={logout}>Sign out</button>
      </nav>
      {view === "home" ? <Dashboard /> : <MyBookings />}
    </>
  );
}
