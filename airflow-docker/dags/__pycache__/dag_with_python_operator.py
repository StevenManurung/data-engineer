from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta

default_args = {
  'owner': 'steven',
  'retries': 5,
  'retry_delay' : timedelta(minutes=2)
}

def greet(ti):
  first_name = ti.xcom_pull(task_ids='get_name', key='first_name')
  last_name = ti.xcom_pull(task_ids='get_name', key='last_name')
  age = ti.xcom_pull(task_ids='get_age', key = 'age')
  print(f"Halo nama saya {first_name} {last_name}, umur saya {age}")
  
def get_name(ti):
  ti.xcom_push(key='first_name', value='Steven')
  ti.xcom_push(key='last_name', value='Manurung')
  
def get_age(ti):
  ti.xcom_push(key='age', value=23)

with DAG(
  dag_id = 'dag_with_python_operator_v7',
  default_args = default_args,
  description = 'This is dag using python operator',
  start_date = datetime(2026, 6, 13, 23, 3),
  schedule = '@daily'
) as dag:
  task1 = PythonOperator(
    task_id = 'greet',
    python_callable = greet
    # op_kwargs={'age':'23'}
  )
  
  task2 = PythonOperator(
    task_id = 'get_name',
    python_callable = get_name
  )
  
  task3 = PythonOperator(
    task_id= 'get_age',
    python_callable = get_age
  )
  
  [task2, task3] >> task1 # agar menjalankan get_name terlebih dahulu lalu menjalankan greet