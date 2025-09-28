from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime
from plugins.scripts.scripts import generate_large_sales_data, process_data, serve_data


default_args = {
    "owner": "hafiz",
    "retries": 1,
}

with DAG(
    dag_id="sales_etl_pipeline",
    start_date=datetime(2025, 9, 1),
    schedule_interval="@daily",
    catchup=False,
    default_args=default_args
):
    generate = PythonOperator(
        task_id="generate_large_sales_data",
        python_callable=generate_large_sales_data
    )

    process = PythonOperator(
        task_id="process_data",
        python_callable=process_data
    )

    load = PythonOperator(
        task_id="serve_data",
        python_callable=serve_data
    )

    generate >> process >> load