# Retail Sales ETL

Fetch demo retail orders from DummyJSON, validate completed orders and upsert into PostgreSQL.

Educational Apache Airflow 3.0 project for a Python developer portfolio. Uses demo data, not production customer data.

## Schedule
`0 8 * * *` (UTC); catchup disabled; two retries on failure.

## Quick start
Requires Docker Compose and sufficient memory (4 GB recommended).

```sh
docker compose up --build
```

Open http://localhost:8080, sign in using credentials printed in Airflow standalone logs (or the generated simple-auth password file), unpause the DAG and trigger it manually. Inspect task logs and Graph view. The standalone setup is for local learning only.

## Tests
```sh
python -m pip install pytest psycopg2-binary==2.9.10
PYTHONPATH=dags pytest -q
```

## Troubleshooting
Inspect the failed task traceback, fix input or configuration, then clear the failed task to retry. Check scheduler logs if a scheduled run is missing. External API access is required for the retail demo.

## Status
Source implementation; runtime verification and screenshots are pending.
