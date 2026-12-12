import { createContext, useContext, useState } from "react";
import { setToken } from "../api/client";
import { authApi } from "../api/services";

const AuthContext = createContext(null);
export const useAuth = () => useContext(AuthContext);

export function AuthProvider({ children }) {
  const [role, setRole] = useState(sessionStorage.getItem("role"));

  async function login(credentials) {
    const data = await authApi.login(credentials);
    setToken(data.token);
    sessionStorage.setItem("role", data.role);
    setRole(data.role);
  }

  function logout() {
    setToken(null);
    sessionStorage.removeItem("role");
    setRole(null);
  }

  return <AuthContext.Provider value={{ role, login, logout }}>{children}</AuthContext.Provider>;
}
