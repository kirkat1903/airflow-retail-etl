from datetime import timedelta
import pendulum
from airflow.sdk import dag, task

@dag(dag_id="retail_etl", schedule="0 8 * * *",
     start_date=pendulum.datetime(2025, 1, 1, tz="UTC"),
     catchup=False, default_args={"retries": 2, "retry_delay": timedelta(minutes=2)},
     tags=["retail", "etl"])
def retail_etl():
    @task
    def extract():
        import json
        from urllib.request import urlopen
        with urlopen("https://dummyjson.com/carts?limit=30", timeout=30) as response:
            return json.load(response)["carts"]

    @task
    def transform(carts):
        from pipeline_logic import normalize
        return normalize(carts)

    @task
    def load(rows):
        import os
        import psycopg2
        from psycopg2.extras import execute_values
        with psycopg2.connect(os.environ["RETAIL_DB_DSN"]) as conn:
            with conn.cursor() as cur:
                cur.execute("""CREATE TABLE IF NOT EXISTS order_lines (
                    order_id integer, product_id integer, quantity integer,
                    price numeric(12,2), PRIMARY KEY(order_id, product_id))""")
                if rows:
                    execute_values(cur, """INSERT INTO order_lines VALUES %s
                        ON CONFLICT (order_id, product_id) DO UPDATE SET
                        quantity=EXCLUDED.quantity, price=EXCLUDED.price""", rows)
        return len(rows)

    load(transform(extract()))

retail_etl()
