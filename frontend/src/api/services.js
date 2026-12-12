import { request } from "./client";

export const authApi = {
  register: (body) => request("/auth/register", "POST", body),
  login: (body) => request("/auth/login", "POST", body),
};

export const eventApi = {
  search: (filters) => {
    const query = new URLSearchParams(Object.entries(filters).filter(([, v]) => v !== ""));
    return request(`/events/search?${query}`);
  },
  save: (id, body) => request(id ? `/events/${id}` : "/events", id ? "PUT" : "POST", body),
  remove: (id) => request(`/events/${id}`, "DELETE"),
  addSeats: (id, seats) => request(`/events/${id}/add-seats`, "POST", { seats }),
  book: (id, tickets) => request(`/events/${id}/book`, "POST", { tickets }),
};

export const bookingApi = {
  mine: () => request("/bookings/me"),
  cancel: (id, tickets) => request(`/bookings/${id}/cancel`, "POST", { tickets }),
};
