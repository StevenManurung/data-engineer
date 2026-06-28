from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
  'owner' : 'steven',
  'retries' : 5,
  'retry_delay' : timedelta(minutes=5)
}

with DAG(
  dag_id = 'dag_schedule_using_cron_v03',
  default_args = default_args,
  start_date = datetime(2026, 6, 15),
  schedule = '0 3 * * Tue-Fri'
) as dag:
  task1 = BashOperator(
    task_id = 'task1',
    bash_command = 'echo building dag schedule using cron'
  )