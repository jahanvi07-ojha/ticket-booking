import { cleanup, render, screen } from "@testing-library/react";
import { afterEach, expect, test } from "vitest";
import EventCard from "./EventCard";

afterEach(cleanup);
const event = { name: "Rock", venue: "Arena", category: "concert", price: 100, seats: 5, starts_at: "2099-01-01T00:00:00Z" };

test.each([
  ["Book", {}, false],
  ["Sold out", { seats: 0 }, true],
  ["Started", { starts_at: "2020-01-01T00:00:00Z" }, true],
])("%s button state", (label, changes, disabled) => {
  render(<EventCard event={{ ...event, ...changes }} />);
  expect(screen.getByRole("button", { name: label }).disabled).toBe(disabled);
});
