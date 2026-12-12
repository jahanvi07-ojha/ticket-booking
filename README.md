# TicketBox: Event Ticket Booking System

A full-stack app where users find upcoming events and book tickets, and admins manage events and seats. The interface uses a dark, streaming-service style.

## Features
**Users**
- Register and log in (JWT authentication)
- Browse upcoming events, grouped by category, with pagination
- Search by name, venue, category, date range and price range
- Book tickets. The button is disabled for sold-out or started events
- View and cancel bookings

**Admins**
- Add, edit and delete events, and add seats
- Set a cover image for an event
- Pop-up notifications for the result of event actions

**Business rules**
- Event codes are unique
- Ticket counts are whole numbers from 1 up to the seats available
- Past events cannot be booked
- Only the owner can cancel a booking, before the event starts, and a cancelled booking cannot be cancelled again
- An event with confirmed bookings cannot be deleted

**Beyond the assessment:** partial cancellation. Cancelling without a ticket count still cancels the whole booking.

## Tech stack
| Layer | Technology |
|---|---|
| Backend | Python, Django REST Framework, PyJWT |
| Database | MongoDB (PyMongo) |
| Frontend | React, Vite, Tailwind CSS |
| Tests | pytest with mongomock; Vitest with React Testing Library |

## Architecture
```
backend/
  api/handlers/       HTTP requests and responses
  api/services/       business rules
  api/repositories/   MongoDB access
  api/container.py    wires dependencies together
  config/             Django settings and routes
  tests/
frontend/src/
  api/  context/  hooks/  components/  pages/  utils/
```
Each layer has one responsibility, and services receive their repositories through the constructor. Seats are reserved in a single database operation, so simultaneous requests cannot oversell an event.

## Setup
**Prerequisites:** Python 3.9+, Node.js 18+, MongoDB running on `localhost:27017`. Commands below are for Windows PowerShell.

### Backend
```powershell
cd backend
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python manage.py runserver
```
The API runs at `http://127.0.0.1:8000`. On macOS or Linux, use `.venv/bin/python`.

| Variable | Default | Purpose |
|---|---|---|
| `SECRET_KEY` | development value | Signs tokens. Set your own outside local use |
| `MONGO_URI` | `mongodb://localhost:27017` | Database server |
| `MONGO_DB` | `ticketing` | Database name |
| `ADMIN_EMAILS` | `admin@example.com` | Comma-separated admin emails |
| `ALLOWED_HOSTS` | `localhost,127.0.0.1,testserver` | Django allowed hosts |

### Frontend
In a second terminal:
```powershell
cd frontend
npm install
npm run dev
```
Open `http://localhost:5173`.

**Admin access:** register with an email listed in `ADMIN_EMAILS`. There is no email verification, so this approach is for local use only.

## API
All routes except register and login need `Authorization: Bearer <token>`.

| Method | Path | Access | Body |
|---|---|---|---|
| POST | `/api/auth/register` | Public | `email`, `password` |
| POST | `/api/auth/login` | Public | `email`, `password` |
| GET | `/api/events` | User | |
| GET | `/api/events/search` | User | |
| POST | `/api/events` | Admin | event fields |
| PUT | `/api/events/:id` | Admin | event fields |
| DELETE | `/api/events/:id` | Admin | |
| POST | `/api/events/:id/add-seats` | Admin | `{"seats": 50}` |
| POST | `/api/events/:id/book` | User | `{"tickets": 2}` |
| GET | `/api/bookings/me` | User | |
| POST | `/api/bookings/:id/cancel` | Owner | optional `{"tickets": 3}` |

**Event fields:** `code`, `name`, `venue`, `category` (concert, conference, sports, theatre), `starts_at`, `price`, `seats`, optional `image_url`.

**Search parameters:** `name`, `venue`, `category`, `date_from`, `date_to`, `min_price`, `max_price`, `page`, `page_size`.

## Tests
```powershell
cd backend
.venv\Scripts\python -m pytest --cov=api

cd ..\frontend
npm test
```
ADMIN LOGIN- EMAIL-admin@example.com
              password-password123


## My AI Usage
**Tool:** Claude (Anthropic).

**How I used it**
- Claude generated the initial backend, its tests and the React frontend from the assessment text.
- Claude wrote the code and test steps for later changes, which I applied to the project.
- I used it to debug setup, Git, configuration and frontend errors, and to improve the design.
- I set up and ran the project on my machine and made the commits, with Claude as co-author.

The unedited chat history is https://claude.ai/share/3eaba07a-7fbf-4118-bce3-7cea8e6f3cbf this is the link of it.
