from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
  'owner' : 'steven',
  'retries' : 5,
  'retry_delay' : timedelta(minutes=2)
}

with DAG(
  dag_id = 'dag_with_catchup_and_backfill_v02',
  default_args = default_args,
  start_date = datetime(2026, 6, 10),
  schedule = '@daily',
  catchup = True
) as dag:
  task1 = BashOperator(
    task_id = 'first_task',
    bash_command = 'echo hello!!'
  )
    