# RentFlow

**RentFlow** is a modern, open-source property management platform for landlords and property managers. It provides REST APIs and a React dashboard for managing tenants, leases, payments, and reporting.

## Features

- FastAPI backend with PostgreSQL, Celery, and Redis
- Webhook endpoint for ingesting rent events (API key protected)
- CRUD for leases, tenants, payments
- Aggregated KPIs and reporting endpoints (CSV/XLSX export)
- React + Vite frontend dashboard (login, KPIs, tables, upload, export)
- Docker Compose for local dev (Postgres, Redis, backend, worker, frontend)
- Alembic migrations, seed/sample data
- Celery ETL worker for daily aggregates
- Prometheus metrics endpoint
- API docs (Swagger UI)
- CI: GitHub Actions, linting, tests

## Quickstart

### 1. Clone and configure

```sh
git clone https://github.com/sukanyaghosh74/rentflow.git
cd rentflow
cp .env.example .env
```

Edit `.env` as needed (see below for variables).

### 2. Build and start all services

```sh
make build
make up
```

Or directly:

```sh
docker-compose up --build
```

### 3. Apply migrations and seed data

```sh
make migrate
make seed
```

### 4. Access

- **Dashboard:** http://localhost:5173
- **API docs:** http://localhost:8000/docs

### 5. Run tests

```sh
make test
```

Or inside the backend container:

```sh
docker-compose exec backend pytest
```

### 6. Run Celery worker

```sh
make worker
```

Or:

```sh
docker-compose up worker
```

## API Usage

#### Webhook (API key required)

```sh
curl -X POST http://localhost:8000/v1/webhooks/rent_events \
  -H "X-API-KEY: test_webhook_key" \
  -H "Content-Type: application/json" \
  -d @sample_data/sample_rent_events.json
```

#### Auth (login)

```sh
curl -X POST http://localhost:8000/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin"}'
```

#### Export reports

```sh
curl "http://localhost:8000/v1/reports/export?format=csv" -o report.csv
curl "http://localhost:8000/v1/reports/export?format=xlsx" -o report.xlsx
```

## Environment Variables

See `.env.example` for all variables and defaults.

## Production Notes

- Use managed Postgres/Redis in production.
- Set strong API keys and JWT secrets.
- Set up HTTPS and secure CORS.
- Use CI/CD for deploys.
- Scale backend/worker as needed.

## Makefile Commands

- `make build` — Build all images
- `make up` — Start all services
- `make migrate` — Run Alembic migrations
- `make seed` — Seed sample data
- `make test` — Run backend tests
- `make worker` — Start Celery worker

## License

MIT

---

See [docs/architecture.md](docs/architecture.md) for architecture and data flow.
