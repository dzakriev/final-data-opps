from datetime import datetime

from airflow import DAG
from airflow.operators.python import PythonOperator


def ping() -> None:
    print("Airflow DAG is running")


with DAG(
    dag_id="healthcheck_dag",
    start_date=datetime(2025, 1, 1),
    schedule="@daily",
    catchup=False,
    tags=["healthcheck"],
) as dag:
    PythonOperator(task_id="ping_task", python_callable=ping)
