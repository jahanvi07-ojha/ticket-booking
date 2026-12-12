import { useState } from "react";
import { authApi } from "../api/services";
import { useAuth } from "../context/AuthContext";

export default function AuthPage() {
  const { login } = useAuth();
  const [isNew, setNew] = useState(false);
  const [form, setForm] = useState({ email: "", password: "" });
  const [error, setError] = useState("");

  async function submit(e) {
    e.preventDefault();
    try {
      if (isNew) await authApi.register(form);
      await login(form);
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <main className="flex min-h-screen items-center justify-center bg-gradient-to-br from-red-950 via-black to-black p-4">
      <form onSubmit={submit} className="w-full max-w-sm space-y-4 rounded-lg bg-black/80 p-8">
        <h1 className="text-3xl font-black tracking-wider text-red-600">TICKETBOX</h1>
        <h2 className="text-2xl font-bold">{isNew ? "Sign Up" : "Sign In"}</h2>
        {["email", "password"].map((key) => (
          <input key={key} className="field" type={key} placeholder={key} required minLength={key === "password" ? 8 : undefined}
            value={form[key]} onChange={(e) => setForm({ ...form, [key]: e.target.value })} />
        ))}
        {error && <p className="text-red-400">{error}</p>}
        <button className="btn w-full">{isNew ? "Sign Up" : "Sign In"}</button>
        <button type="button" className="text-neutral-400" onClick={() => setNew(!isNew)}>
          {isNew ? "Have an account? Sign in" : "New here? Sign up now"}
        </button>
      </form>
    </main>
  );
}
