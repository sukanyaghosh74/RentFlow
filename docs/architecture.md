# RentFlow Architecture

## Overview

RentFlow is a modular, containerized property management platform. It ingests rent/lease/payment events via webhooks, normalizes and stores them, runs ETL jobs for reporting, and exposes a React dashboard.

## Architecture Diagram (textual)

```
[Vendor Webhooks] ---> [FastAPI Backend] ---> [Postgres]
                                 |                ^
                                 v                |
                        [Celery ETL Worker]      |
                                 |                |
                                 v                |
                        [Daily Reports Table] <---+
                                 ^
                                 |
                        [React Dashboard (Vite)]
```

## Data Flow

1. **Webhook**: External vendors POST rent/lease/payment events to `/v1/webhooks/rent_events` (API key required).
2. **Normalization**: Backend maps vendor-specific payloads to canonical models (Property, Unit, Tenant, Lease, Payment, Event).
3. **Storage**: Data is stored in Postgres.
4. **ETL**: Celery worker runs scheduled jobs (hourly/daily) to compute aggregates and populate `daily_reports`.
5. **Reporting**: Backend exposes endpoints for KPIs, daily reports, and CSV/XLSX export.
6. **Frontend**: React dashboard fetches KPIs, tables, and allows CSV upload/export.

## Schema Explanation

- **Property**: Building or property (id, name, address)
- **Unit**: Apartment/unit in a property (id, property_id, number, floor, bedrooms)
- **Tenant**: Person renting a unit (id, name, email, phone)
- **Lease**: Lease agreement (id, unit_id, tenant_id, start_date, end_date, rent_amount, is_active)
- **Payment**: Rent payment (id, lease_id, amount, date, method)
- **Event**: Raw webhook event (id, vendor, event_type, raw_payload, normalized, created_at, processed_at)
- **DailyReport**: Aggregated KPIs per day (id, date, total_rent_collected, delinquent_units, occupancy_rate)

## Key Decisions

- **API Key Auth**: Webhook endpoints require `X-API-KEY` header checked against `RENTFLOW_WEBHOOK_API_KEY`.
- **JWT Auth**: Dashboard uses minimal JWT login (hardcoded admin/admin for MVP).
- **Normalization**: Two vendor shapes handled in `normalization.py` (see sample data).
- **ETL**: Celery + Redis for scheduled jobs; sample DAG provided for Airflow pattern.
- **Exports**: CSV via pandas, Excel via openpyxl.
- **Testing**: Pytest for unit/integration, SQLite for test DB (for speed).
- **Observability**: Prometheus metrics endpoint at `/metrics`.
- **Containerization**: Docker Compose for local dev; production notes in README.
- **CI**: GitHub Actions runs lint, tests, and migrations.

## Alternatives Considered

- **Async ORM**: Chose SQLAlchemy (sync) for simplicity and compatibility with Celery.
- **Airflow**: Not included by default; Celery covers ETL needs for MVP.
- **User Management**: Full user system omitted for MVP; can be added later.

---
