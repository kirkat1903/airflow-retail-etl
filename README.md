# Retail Sales ETL

Educational Airflow 3.0 pipeline: DummyJSON carts → validate order lines → PostgreSQL upsert. Daily 08:00 UTC; two retries; catchup disabled.

## Run
```sh
docker compose up --build
```
Open http://localhost:8080, use credentials from standalone logs, unpause `retail_etl` and trigger it. Requires internet access for DummyJSON. Demo credentials are local only.

## Tests
```sh
python -m pip install pytest
python -m pytest -q
```
Inspect Graph and task logs; clear failed tasks after resolving errors. Source published; runtime validation pending.
