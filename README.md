# Reportly

A mobile app that generates a daily report of US dollar exchange rates.

- **Backend** (`backend/`): Django REST Framework, Celery, Redis, SQLite
- **Mobile** (`mobile/`): Expo, React Native, TypeScript

Rates come from [open.er-api.com](https://open.er-api.com).

## Run the backend

Requires Docker.

```bash
cd backend
docker compose up --build -d
docker compose exec web python manage.py migrate
```

The API runs at `http://localhost:8000`.

## Run the mobile app

Requires Node.js, with the backend already running.

```bash
cd mobile
npm install
npx expo start
```

Press `i` for the iOS simulator, or scan the QR code with a phone on the same Wi-Fi.

To use a phone, add your computer's IP address to `ALLOWED_HOSTS` in
`backend/reportly/settings.py`. Otherwise Django answers with a 400 error.

## API

| Method | Endpoint | Description |
| --- | --- | --- |
| `POST` | `/api/reports/generate/` | Start generating today's report |
| `GET` | `/api/reports/today/` | Get today's report, or 404 if there isn't one |

A report's status is `pending`, `completed` or `failed`.

## Run the tests

```bash
cd backend
docker compose exec web python manage.py test
```
