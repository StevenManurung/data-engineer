from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

default_args = {
  'owner' : 'airflow',
  'retries' : 5,
  'retry_delay' : timedelta(minutes=2)
}

def get_sklearn():
  import sklearn
  print(f"Sklearn version : {sklearn.__version__}")

with DAG(
  default_args = default_args,
  dag_id = 'dag_with_python_dependencies_v01',
  start_date = datetime(2026, 6, 24),
  schedule = '@daily'
) as dag:
  check_version = PythonOperator(
    task_id = 'check_version_task',
    python_callable = get_sklearn
  )
  
  check_version