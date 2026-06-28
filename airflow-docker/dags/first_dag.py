from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

default_args = {
  'owner' : 'Steven',
  'retries' : 5,
  'retry_delay' : timedelta(minutes=2)
}

with DAG(
  dag_id= 'first_dag_v4',
  default_args= default_args,
  description= 'This is the first dag that we write',
  start_date= datetime(2026,6,13,9,43),
  schedule= '@daily'
) as dag:
  task1= BashOperator(
    task_id= 'first_task',
    bash_command= 'echo hello world, this is the first task'
  )
  
  task2= BashOperator(
    task_id= 'second_task',
    bash_command= 'echo hey, i am task 2 will be running after task 1'
  )
  
  task3= BashOperator(
    task_id= 'third_task',
    bash_command= 'echo hey, i am task 3 and will be running after task 1 same as task 2'
  )
  
  # task dependency method 1
  # task1.set_downstream(task2)
  # task1.set_downstream(task3)
  
  # task dependency method 2
  # task1 >> task2
  # task1 >> task3
  
  # task dependency method 1
  task1 >> [task2, task3]