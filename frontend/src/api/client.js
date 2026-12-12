let token = sessionStorage.getItem("token");

export function setToken(value) {
  token = value;
  value ? sessionStorage.setItem("token", value) : sessionStorage.removeItem("token");
}

function message(data) {
  if (data.detail) return data.detail;
  return Object.entries(data).map(([key, value]) => `${key}: ${[value].flat().join(" ")}`).join(", ");
}

export async function request(path, method = "GET", body) {
  const headers = { "Content-Type": "application/json" };
  if (token) headers.Authorization = `Bearer ${token}`;
  const response = await fetch(`/api${path}`, { method, headers, body: body && JSON.stringify(body) });
  if (response.status === 204) return null;
  const data = await response.json().catch(() => ({ detail: "Server error. Is the backend running?" }));
  if (response.status === 401 && token) {
    setToken(null);
    sessionStorage.removeItem("role");
    window.location.reload();
  }
  if (!response.ok) throw new Error(message(data));
  return data;
}
